#!/usr/bin/env python3
"""
Harness that lets a simulated participant (an LLM agent playing a persona) take
part in the robot-barista study, following the real protocol step by step.

    python study/simulation/sim.py P01 next          # what happens next / continue
    python study/simulation/sim.py P01 say "Hi, ..." # speak to the robot
    python study/simulation/sim.py P01 submit FILE   # hand in a questionnaire (JSON)
    python study/simulation/sim.py P01 status

REAL (the same code and model as the study build):
  - the robot's language model: AsyncLLMHandler with the study system prompt, the
    local nvidia-nemotron-3-nano-4b in LM Studio, streaming, history with tags
  - main.py's Robot methods, called directly: canned greeting, expression-tag
    parsing/stripping, sentence-by-sentence speech queueing, the fallback line,
    the condition switch (showExpression) and the SessionLogger event log
  - the face: snapshots rendered by the real RobotFace class (render_faces.py)
  - the procedure: counterbalancing.csv, order cards, experimenter-script wording,
    the three questionnaires with the same items in the same order

  - speech recognition: the participant's words are spoken by a per-participant
    Piper voice, passed through a room/laptop-microphone model and transcribed by the
    robot's own SpeechDetector._transcribe (Faster-Whisper tiny.en). The robot
    answers what it HEARD, recognition errors included (speech_sim.py).

SIMULATED (see README.md for what this means for the results):
  - the participant's voice is synthetic (no real accents; see speech_sim.py)
  - Piper TTS: the participant reads the reply instead of hearing it
  - the screen: per turn the participant sees three frames (waiting / speaking /
    afterwards) rendered by the real RobotFace, instead of the live animation
  - camera: the participant is assumed to sit in front of the robot throughout
  - time: a virtual clock built from the real durations of the synthesised speech
    (participant and robot voices), the 3 s silence timeout, and the measured ASR and
    LLM times. ASR + LLM run under a lock, so parallel participants don't slow each
    other down.
"""
import argparse
import asyncio
import contextlib
import csv
import fcntl
import json
import os
import random
import re
import shutil
import sys
import time
import types
import zlib
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ROBOT_DIR = os.path.join(ROOT, "advanced_topics_HRI_assignment")
STUDY = os.path.join(ROOT, "study")
OPS = os.path.join(HERE, ".operator")
PARTS = os.path.join(HERE, "participants")
LOGS = os.path.join(HERE, "logs")
FACES = os.path.join(HERE, "faces")
LLM_URL = os.environ.get("SIM_LLM_URL", "http://localhost:1234/v1")

# ---- virtual clock (seconds) ----
USER_REACTION_S = 1.0    # pause before the participant starts talking
SILENCE_TIMEOUT_S = 3.0  # end-of-utterance silence timeout used by main.py
SENTENCE_GAP_S = 0.15    # gap between two queued sentences in RobotVoice
NO_ANSWER_PROMPT_S = 10.0  # script: robot silent ~10 s -> "Please try saying that again."
TIME_LIMIT_S = 180.0     # protocol: stop after 3 minutes
MAX_USER_TURNS = 15      # safety net, never reached in a normal session

# Facilitator stop rule when the robot confirms without the [PLAYFUL] tag: a
# confirmation phrase in a reply that does not end with a question.
CONFIRM_RE = re.compile(
    r"coming (right )?up|being made|on (its|it's|the) way|right (up|away|out)|"
    r"(i'?ll|we'?ll|let me) (make|whip up|start|prepare|get (that|it|this|your \w+) (started|going|made|ready))|"
    r"(making|preparing|brewing) (it|that|this|your|one)|will be ready|"
    r"get (that|it|this|your \w+) (started|going|made)|ready (shortly|soon|in)",
    re.I)

# ...and the reply has to name a drink: the robot is stating an order, not just
# saying something friendly ("we'll get it on the menu soon").
DRINK_RE = re.compile(r"espresso|americano|cappuccino|latte|flat white|mocha|chocolate|"
                      r"matcha|tea|coffee|brew|drink|order|\byour\b|\bsmall\b|\bmedium\b|"
                      r"\blarge\b", re.I)

CARDS = {
    "A": ("A **medium latte** with **oat milk** and **vanilla syrup**.",
          "Before you order, ask the barista whether they have a **pumpkin spice latte**."),
    "B": ("A **large cappuccino** with **whole milk** and an **extra shot**.",
          "Before you order, ask the barista whether they have a **matcha latte**."),
}

GENDERS = ["woman", "man", "non-binary", "prefer not to say", "other"]
PRE_COLS = ["age", "gender", "field_of_study", "english_comfort", "ai_chatbot_use",
            "voice_assistant_use", "robot_experience", "programming_experience"] + \
           [f"nars_{i}" for i in range(1, 15)]
POST_COLS = None  # filled from the template header


def post_cols():
    with open(os.path.join(STUDY, "data_templates", "post.csv")) as f:
        return f.readline().strip().split(",")[2:]


# ------------------------------------------------------------------ state

def state_path(pid):
    return os.path.join(OPS, f"{pid}.json")


def pdir(pid, *parts):
    return os.path.join(PARTS, pid, *parts)


def schedule(pid):
    with open(os.path.join(STUDY, "counterbalancing.csv")) as f:
        for row in csv.DictReader(f):
            if row["participant"].upper() == pid:
                return {"1": {"condition": row["session1_condition"], "card": row["session1_card"]},
                        "2": {"condition": row["session2_condition"], "card": row["session2_card"]}}
    if pid.startswith("T"):  # harness self-test
        return {"1": {"condition": "improved", "card": "A"},
                "2": {"condition": "baseline", "card": "B"}}
    sys.exit(f"{pid} is not in study/counterbalancing.csv")


def load_state(pid):
    path = state_path(pid)
    if not os.path.exists(path):
        if not os.path.exists(pdir(pid, "persona.md")) and not pid.startswith("T"):
            sys.exit(f"No persona for {pid} ({pdir(pid, 'persona.md')}).")
        os.makedirs(OPS, exist_ok=True)
        os.makedirs(pdir(pid, "view"), exist_ok=True)
        os.makedirs(pdir(pid, "forms"), exist_ok=True)
        st = {"participant": pid, "stage": "welcome", "sessions": schedule(pid),
              "current": None, "created": datetime.now().isoformat(timespec="seconds")}
        save_state(st)
    with open(path) as f:
        return json.load(f)


def save_state(st):
    tmp = state_path(st["participant"]) + ".tmp"
    with open(tmp, "w") as f:
        json.dump(st, f, indent=1, ensure_ascii=False)
    os.replace(tmp, state_path(st["participant"]))


# ------------------------------------------------------------------ robot

class VirtualClock:
    """Session time: a saved base value plus real time elapsed since the last set()."""

    def __init__(self, value=0.0):
        self.set(value)

    def set(self, value):
        self.base = float(value)
        self.anchor = time.monotonic()

    def now(self):
        return self.base + (time.monotonic() - self.anchor)


def import_robot():
    """Import main.py with the hardware modules stubbed out (no mic, camera, TTS)."""
    os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
    if ROBOT_DIR not in sys.path:
        sys.path.insert(0, ROBOT_DIR)
    for mod, cls in (("face_detector", "FaceDetector"), ("speech_handler", "SpeechDetector"),
                     ("voice_handler", "RobotVoice")):
        if mod not in sys.modules:
            m = types.ModuleType(mod)
            setattr(m, cls, object)
            sys.modules[mod] = m
    import main as robot_main
    import llm_handler
    import session_logger
    return robot_main, llm_handler, session_logger


def build_robot(st, debug):
    robot_main, llm_handler, session_logger = import_robot()
    RobotExpression = robot_main.RobotExpression
    cur = st["current"]
    clock = VirtualClock(cur["vclock"])

    class SimLogger(session_logger.SessionLogger):
        """SessionLogger writing the same events, on the virtual clock, resumable."""

        def __init__(self):
            super().__init__(LOGS)
            self.turn_tags = []

        def _elapsed(self):
            return None if self.session_start is None else round(clock.now(), 3)

        def open(self, path, meta, counters):
            self._file = open(path, "a", encoding="utf-8")
            self.session_id = os.path.basename(path)[:-6]
            self.session_start = 0.0
            self.meta = meta
            for k, v in counters.items():
                setattr(self, k, v)

        def counters(self):
            return {k: getattr(self, k) for k in (
                "_turns", "_tagged_replies", "_untagged_replies", "_tag_counts",
                "_first_order_confirmed_at", "_latencies")}

        def reply_tag(self, tag):
            self.turn_tags.append(tag)
            super().reply_tag(tag)

        def late_tag(self, tag):
            self.turn_tags.append(tag)
            super().late_tag(tag)

    class FakeFace:
        current_expression = RobotExpression.NEUTRAL

        def set_expression(self, e):
            self.current_expression = e

        def set_state(self, s):
            pass

    class FakeMic:
        last_voice_time = None

        def pause_voice_detection(self, paused):
            pass

    class FakeVoice:
        """Collects what would be spoken, with the expression on screen at that moment."""

        def __init__(self, face):
            self.face = face
            self.segments = []

        def speak(self, text):
            self.segments.append({"text": text, "expr": self.face.current_expression.name,
                                  "t": clock.now()})

        enqueue = speak

        def flush(self):
            pass

        def is_speaking(self):
            return False

        def wait_until_idle(self, timeout=None):
            return False  # the queued speech is still "playing"; we end it ourselves

    class SimRobot(robot_main.Robot):
        def __init__(self):  # deliberately not calling Robot.__init__ (no hardware)
            self.condition = cur["condition"]
            self.participant = st["participant"]
            self.use_camera_hint = False
            self.session_index = cur["session"]
            self.turn_id = 0
            self.reply_in_progress = False
            self.robot_turn_open = False
            self.turn_requested_at = None
            self.turn_voice_end_at = None
            self.face_visible = True
            self.expression_hint = None
            self.has_greeted = cur["has_greeted"]
            self.logger = SimLogger()
            self.robot_face = FakeFace()
            self.speech_detection = FakeMic()
            self.robot_voice = FakeVoice(self.robot_face)
            with contextlib.redirect_stdout(debug):
                self.llm_handler = llm_handler.AsyncLLMHandler(base_url=LLM_URL,
                                                                use_camera_hint=False)
            for u, a in cur["history"]:
                self.llm_handler.conversation_history.append(
                    llm_handler.ConversationTurn(u, a, datetime.now()))

    robot = SimRobot()
    return robot, clock, robot_main


def save_robot(st, robot, clock):
    cur = st["current"]
    cur["history"] = [[t.user_message, t.assistant_response]
                      for t in robot.llm_handler.conversation_history]
    cur["vclock"] = round(clock.now(), 3)
    cur["has_greeted"] = robot.has_greeted
    cur["logger"] = robot.logger.counters()


@contextlib.contextmanager
def llm_lock():
    os.makedirs(OPS, exist_ok=True)
    with open(os.path.join(OPS, "llm.lock"), "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def speech_seconds(segments):
    """Real duration of the robot's Piper voice saying these segments."""
    import speech_sim
    return (sum(speech_sim.robot_speech_seconds(s["text"]) for s in segments)
            + SENTENCE_GAP_S * max(0, len(segments) - 1))


def voice_for(pid):
    with open(os.path.join(HERE, "participant_voices.json")) as f:
        return json.load(f).get(pid, {"voice": "en_US-ryan-medium", "length_scale": 1.0,
                                      "snr_db": 24})


def make_strip(frames, dst):
    """Frames left to right with small captions: what the screen looked like this turn."""
    from PIL import Image, ImageDraw
    w = 300
    ims = []
    for path, _ in frames:
        im = Image.open(path).convert("RGB")
        ims.append(im.resize((w, round(im.height * w / im.width))))
    h = ims[0].height
    strip = Image.new("RGB", (w * len(ims) + 6 * (len(ims) - 1), h + 22), (20, 20, 20))
    d = ImageDraw.Draw(strip)
    for i, (im, (_, caption)) in enumerate(zip(ims, frames)):
        x = i * (w + 6)
        strip.paste(im, (x, 0))
        d.text((x + 6, h + 5), caption, fill=(170, 170, 170))
    strip.save(dst)


def show_reply(st, segments, intro):
    """Copy a face snapshot per run of same-expression speech and print the reply."""
    pid, cur = st["participant"], st["current"]
    cur["replies"] += 1
    n, r = cur["session"], cur["replies"]
    runs = []
    for s in segments:
        if runs and runs[-1]["expr"] == s["expr"]:
            runs[-1]["text"] += " " + s["text"]
        else:
            runs.append({"expr": s["expr"], "text": s["text"]})
    out = [intro]
    # Screen this turn: idle while waiting, the face while speaking (one frame per
    # run of same-expression speech; mouth shape varies by turn, identically in both
    # conditions), idle again afterwards. Idle is neutral in both conditions.
    frames = [(os.path.join(FACES, f"idle_{r % 2}.png"), "while you waited")]
    for i, run in enumerate(runs):
        frame = (r + i) % 4
        frames.append((os.path.join(FACES, f"{run['expr'].lower()}_{frame}.png"),
                       "while it spoke" if len(runs) == 1 else f"while it spoke ({i + 1})"))
        out.append(f'ROBOT: "{run["text"]}"')
    frames.append((os.path.join(FACES, f"idle_{(r + 1) % 2}.png"), "afterwards"))
    dst = pdir(pid, "view", f"s{n}_r{r:02d}.png")
    make_strip(frames, dst)
    out.append(f"What the robot's screen looked like during this turn: {dst}")
    text = " ".join(run["text"] for run in runs)
    with open(pdir(pid, f"transcript_s{n}.md"), "a") as f:
        f.write(f"**Robot:** {text}  \n*(screen: `view/{os.path.basename(dst)}`)*\n\n")
    print("\n".join(out))


# ------------------------------------------------------------------ session steps

def start_session(st, n):
    pid = st["participant"]
    sess = st["sessions"][str(n)]
    os.makedirs(LOGS, exist_ok=True)
    log_path = os.path.join(LOGS, f"{pid}_{sess['condition']}_sim-s{n}.jsonl")
    if os.path.exists(log_path):
        os.remove(log_path)
    st["current"] = {"session": n, "condition": sess["condition"], "card": sess["card"],
                     "history": [], "vclock": 0.0, "has_greeted": False, "replies": 0,
                     "log_path": log_path, "logger": {}, "ended": None}
    with open(pdir(pid, f"transcript_s{n}.md"), "w") as f:
        f.write(f"# Conversation {n}\n\n")
    debug = open(os.path.join(OPS, f"{pid}_debug.log"), "a")
    robot, clock, robot_main = build_robot(st, debug)
    meta = {"participant": pid, "condition": sess["condition"], "session_index": n,
            "camera_hint": False, "simulated": True, "card": sess["card"]}
    robot.logger.open(log_path, meta, {})
    robot.logger.log("session_start", **meta)
    robot.logger.log("face_detected")
    clock.set(robot_main.GREET_AFTER_VISIBLE_S)
    random.seed(f"{pid}-s{n}")
    with contextlib.redirect_stdout(debug):
        robot.greetIfNewCustomer()
    segs = list(robot.robot_voice.segments)
    clock.set(clock.now() + speech_seconds(segs))
    with contextlib.redirect_stdout(debug):
        robot.handleRobotVoiceEnded()
    save_robot(st, robot, clock)
    print("You sit down at the marked spot in front of the laptop. The facilitator says "
          "\"Whenever you're ready\" and steps out of your view.\n"
          "About a second after you sit down, the robot speaks first.\n")
    show_reply(st, segs, "")
    print("\nNow talk to the robot with:  python study/simulation/sim.py "
          f"{pid} say \"what you say out loud\"")


def end_session(st, robot, reason, rule):
    cur = st["current"]
    robot.logger.log("facilitator_stop", reason=reason, rule=rule)
    robot.logger.end_session(reason=reason)
    cur["ended"] = reason
    st["stage"] = f"post{cur['session']}"


def say(st, text):
    pid = st["participant"]
    stage = st["stage"]
    if not stage.startswith("session") or st["current"] is None or st["current"]["ended"]:
        sys.exit("You're not in a conversation with the robot right now. Run `next` to see "
                 "what to do.")
    text = " ".join(text.split())
    if not text:
        sys.exit("Say something (the microphone only picks up speech).")
    cur = st["current"]
    debug = open(os.path.join(OPS, f"{pid}_debug.log"), "a")
    with open(pdir(pid, f"transcript_s{cur['session']}.md"), "a") as f:
        f.write(f"**You:** {text}\n\n")
    vcfg = voice_for(pid)
    import speech_sim
    with contextlib.redirect_stdout(debug):  # load models before queueing for the lock
        speech_sim._load_asr()
        speech_sim._load_voice(vcfg["voice"])
        speech_sim._load_voice(speech_sim.ROBOT_VOICE)
    with llm_lock():
        with contextlib.redirect_stdout(debug):
            heard, asr_s, speech_s = speech_sim.hear(
                text, vcfg["voice"], vcfg["length_scale"], vcfg["snr_db"],
                seed=zlib.crc32(f"{pid}-{cur['session']}-{cur['replies']}-{text}".encode()))
        robot, clock, robot_main = build_robot(st, debug)
        robot.logger.open(cur["log_path"], {}, cur["logger"])
        speech_end = cur["vclock"] + USER_REACTION_S + speech_s
        # Simulation-only event: what the participant actually said vs what the ASR heard.
        clock.set(speech_end)
        robot.logger.log("sim_participant_said", text=text, heard=heard, voice=vcfg["voice"],
                         asr_s=round(asr_s, 3), speech_s=round(speech_s, 3))
        if not heard:
            # Nothing transcribed: the robot does not react (main.py ignores empty
            # transcriptions). Per the script, after ~10 s the facilitator prompts.
            clock.set(speech_end + NO_ANSWER_PROMPT_S)
            robot.logger.log("sim_no_transcription")
            ended = clock.now() >= TIME_LIMIT_S
            if ended:
                end_session(st, robot, "time_limit", "3 minutes")
            save_robot(st, robot, clock)
            print("(The robot doesn't react. Its face just idles; it seems it didn't catch "
                  "anything.)\n\nAfter about ten seconds the facilitator says: "
                  "\"Please try saying that again.\"")
            if ended:
                print(END_TEXT.format(pid=pid, n=cur["session"]))
            return
        clock.set(speech_end + SILENCE_TIMEOUT_S + asr_s)
        # main.py measures latency from the last voiced audio block, which is the
        # silence timeout + transcription time before the end-of-speech callback.
        robot.speech_detection.last_voice_time = time.monotonic() - (SILENCE_TIMEOUT_S + asr_s)
        heard_at = speech_end

        async def turn():
            await robot.handle_human_speech_end(heard)  # the robot only gets what it heard
            others = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
            if others:
                await asyncio.gather(*others)

        with contextlib.redirect_stdout(debug):
            asyncio.run(turn())
        segs = list(robot.robot_voice.segments)
        first_t = segs[0]["t"] if segs else clock.now()
        clock.set(max(clock.now(), first_t + speech_seconds(segs)))
        with contextlib.redirect_stdout(debug):
            robot.handleRobotVoiceEnded()

    pause = max(0.0, first_t - heard_at)
    show_reply(st, segs, f"(The robot starts answering about {round(pause * 2) / 2:g} s "
                         "after you stopped talking.)")
    spoken = " ".join(s["text"] for s in segs).strip()
    reason = None
    if "PLAYFUL" in robot.logger.turn_tags:
        reason, rule = "order_confirmed", "PLAYFUL tag"
    elif CONFIRM_RE.search(spoken) and DRINK_RE.search(spoken) and not spoken.endswith("?"):
        reason, rule = "order_confirmed", "confirmation phrase without PLAYFUL tag"
    elif clock.now() >= TIME_LIMIT_S:
        reason, rule = "time_limit", "3 minutes"
    elif robot.logger._turns >= MAX_USER_TURNS:
        reason, rule = "turn_limit", f"{MAX_USER_TURNS} user turns"
    if reason:
        end_session(st, robot, reason, rule)
    save_robot(st, robot, clock)
    if reason:
        print(END_TEXT.format(pid=pid, n=cur["session"]))


# ------------------------------------------------------------------ forms

def need_int(d, key, lo, hi, errors):
    v = d.get(key)
    try:
        iv = int(v)
        if str(v).strip() != str(iv) and not isinstance(v, int):
            raise ValueError
    except (TypeError, ValueError):
        errors.append(f"{key}: expected a whole number {lo}-{hi}, got {v!r}")
        return None
    if not lo <= iv <= hi:
        errors.append(f"{key}: {iv} is outside {lo}-{hi}")
        return None
    return iv


def validate(form, d):
    errors, row = [], {}
    if form == "pre":
        row["age"] = need_int(d, "q2", 16, 99, errors)
        g = str(d.get("q3", "")).strip().lower()
        if g not in GENDERS:
            errors.append(f"q3: one of {GENDERS}")
        row["gender"] = g
        f = str(d.get("q4", "")).strip()
        if not f:
            errors.append("q4: field of study or work is required")
        row["field_of_study"] = f
        for i, col in enumerate(PRE_COLS[3:], start=5):
            row[col] = need_int(d, f"q{i}", 1, 5, errors)
    elif form == "post":
        for i, col in enumerate(post_cols(), start=3):
            row[col] = need_int(d, f"q{i}", 1, 5, errors)
    elif form == "final":
        p = str(d.get("q2", "")).strip().lower()
        p = {"no preference": "none"}.get(p, p)
        if p not in ("1", "2", "none"):
            errors.append('q2: "1", "2" or "none"')
        row["preferred"] = p
        row["preferred_why"] = str(d.get("q3", "")).strip()
        n = str(d.get("q4", "")).strip().lower()
        if n not in ("yes", "no"):
            errors.append('q4: "yes" or "no"')
        row["noticed_difference"] = n
        row["difference_description"] = str(d.get("q5", "")).strip()
        row["comments"] = str(d.get("q6", "")).strip()
        if not row["preferred_why"]:
            errors.append("q3: please say why")
    return row, errors


def submit(st, path):
    pid = st["participant"]
    stage = st["stage"]
    forms = {"pre": ("pre", "pre.json"), "post1": ("post", "post_s1.json"),
             "post2": ("post", "post_s2.json"), "final": ("final", "final.json")}
    if stage not in forms:
        sys.exit("No questionnaire is due right now. Run `next` to see what to do.")
    form, fname = forms[stage]
    if stage == "final" and not os.path.exists(pdir(pid, "notes_s2.md")):
        sys.exit(f"First write your notes on conversation 2 in {pdir(pid, 'notes_s2.md')} "
                 "(see INSTRUCTIONS.md, step 6).")
    try:
        with open(path) as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"Could not read {path}: {e}")
    row, errors = validate(form, data)
    if errors:
        sys.exit("The form is incomplete, nothing was saved:\n  " + "\n  ".join(errors))
    record = {"participant": pid, "submitted": datetime.now().isoformat(timespec="seconds"),
              **({"session": int(stage[-1])} if form == "post" else {}), **row, "raw": data}
    with open(pdir(pid, "forms", fname), "w") as f:
        json.dump(record, f, indent=1, ensure_ascii=False)
    if stage == "pre":
        st["stage"] = "brief1"
        print("Form 1 saved. Run `next` to continue.")
    elif stage == "post1":
        st["stage"] = "brief2"
        print(f"Form 2 for conversation 1 saved.\n-> Now write your notes on conversation 1 "
              f"in {pdir(pid, 'notes_s1.md')} (INSTRUCTIONS.md, step 6), then run `next`.")
    elif stage == "post2":
        st["stage"] = "final"
        print(f"Form 2 for conversation 2 saved.\n-> Now write your notes on conversation 2 "
              f"in {pdir(pid, 'notes_s2.md')} (INSTRUCTIONS.md, step 6).\n"
              f"Then the facilitator says: \"Last, a few short questions comparing the two "
              f"conversations.\"\n-> Fill in FORM 3 (participant_kit/forms.md) and submit it.")
    elif stage == "final":
        st["stage"] = "debrief"
        print(DEBRIEF.format(pid=pid, path=pdir(pid, "impressions.md")))
    save_state(st)


# ------------------------------------------------------------------ texts

END_TEXT = """
The facilitator steps back in: "Thank you, that's the end of this conversation."

You move to the questionnaire table, away from the robot. The facilitator says:
"Please answer these questions about the conversation you just had. Your participant
number is {pid} and this was conversation {n}."

-> Fill in FORM 2 (participant_kit/forms.md) for conversation {n} right away, from
   memory, save it as JSON and submit it:
   python study/simulation/sim.py {pid} submit <file.json>"""

WELCOME = """The facilitator says:

"Hi, thank you for taking part. Today you'll talk to a robot barista: a robot face on
this laptop screen. You'll order a drink from it twice, and after each conversation
you'll fill in a short questionnaire about your impression of the robot. There are no
right or wrong answers. We are evaluating the robot, not you. It takes about twenty
minutes. Please read this consent form, and ask me if anything is unclear."

(You read the consent form: the session is recorded as text logs, data are
anonymised, you can stop at any time. You sign it.)

"First, please fill in this short questionnaire about yourself. Your participant
number is {pid}."

-> Fill in FORM 1 (participant_kit/forms.md), save it as JSON and submit it:
   python study/simulation/sim.py {pid} submit <file.json>"""

INSTRUCT = """The facilitator says:

"The robot hears you through the laptop's microphone and answers out loud. Please
speak normally, in English. When you finish talking, the robot waits a few seconds
before it answers. That's normal. If it doesn't answer, just repeat yourself.

This card tells you what to order. Please read it now, remember it, and then turn it
face down. Order just as you would in a café. The conversation is over when the robot
has confirmed your order. Then I'll let you know."
"""

SECOND = """The facilitator says:

"Now you'll order a second drink. Please read this card, remember it, and turn it
face down. Same as before: the conversation is over when the robot has confirmed your
order."
"""

DEBRIEF = """Form 3 saved.

The facilitator says:

"Thank you. Now I can tell you what we were studying. In one of the two
conversations, the robot's face showed expressions, like smiling or looking sorry,
chosen by its language model to match what it was saying. In the other conversation,
the face stayed neutral. Everything else was identical. We want to know whether the
expressions change how people see the robot. Please don't tell other people who might
take part, because it would affect their answers. Do you have any questions?"

-> Last step: the short debriefing interview. Write {path}
   following INSTRUCTIONS.md, step 8. Your questionnaire answers are already saved and
   can't be changed. Then run:  python study/simulation/sim.py {pid} next"""


def card_text(letter):
    order, question = CARDS[letter]
    return (f"   +--------------------------------------------------------------+\n"
            f"     YOUR ORDER\n\n     {order}\n\n     {question}\n"
            f"   +--------------------------------------------------------------+")


def next_step(st):
    pid, stage = st["participant"], st["stage"]
    cmd = f"python study/simulation/sim.py {pid}"
    if stage == "welcome":
        st["stage"] = "pre"
        save_state(st)
        print(WELCOME.format(pid=pid))
    elif stage == "pre":
        print(f"Fill in FORM 1 (participant_kit/forms.md) and submit it:  {cmd} submit <file.json>")
    elif stage in ("brief1", "brief2"):
        n = int(stage[-1])
        if n == 2 and not os.path.exists(pdir(pid, "notes_s1.md")):
            sys.exit(f"First write your notes on conversation 1 in {pdir(pid, 'notes_s1.md')} "
                     "(INSTRUCTIONS.md, step 6), then run `next` again.")
        st["stage"] = f"ready{n}"
        save_state(st)
        print((INSTRUCT if n == 1 else SECOND) + "\n" + card_text(st["sessions"][str(n)]["card"]))
        print(f"\n(You turn the card face down.) When you're ready to sit down in front of "
              f"the robot, run:  {cmd} next")
    elif stage in ("ready1", "ready2"):
        n = int(stage[-1])
        st["stage"] = f"session{n}"
        save_state(st)
        start_session(st, n)
        save_state(st)
    elif stage.startswith("session"):
        print(f"You're talking to the robot. Speak with:  {cmd} say \"...\"")
    elif stage in ("post1", "post2"):
        print(f"Fill in FORM 2 for conversation {stage[-1]} and submit it:  {cmd} submit <file.json>")
    elif stage == "final":
        print(f"Write notes_s2.md if you haven't, then fill in FORM 3 and submit it:  "
              f"{cmd} submit <file.json>")
    elif stage == "debrief":
        path = pdir(pid, "impressions.md")
        if not os.path.exists(path) or os.path.getsize(path) < 400:
            sys.exit(f"Write your debriefing interview answers to {path} first "
                     "(INSTRUCTIONS.md, step 8).")
        st["stage"] = "done"
        st["finished"] = datetime.now().isoformat(timespec="seconds")
        save_state(st)
        print("The facilitator says: \"Thank you very much for your time!\"\n\n"
              "You are done. Nothing else to do.")
    elif stage == "done":
        print("You have finished the study. Nothing else to do.")


def main():
    ap = argparse.ArgumentParser(description="Simulated participant harness")
    ap.add_argument("participant")
    ap.add_argument("command", choices=["next", "say", "submit", "status"])
    ap.add_argument("arg", nargs="*")
    args = ap.parse_args()
    pid = args.participant.strip().upper()
    st = load_state(pid)
    if args.command == "next":
        next_step(st)
    elif args.command == "say":
        say(st, " ".join(args.arg))
        save_state(st)
    elif args.command == "submit":
        if not args.arg:
            sys.exit("Usage: sim.py PXX submit <file.json>")
        submit(st, args.arg[0])
    elif args.command == "status":
        print(f"{pid}: stage = {st['stage']}")


if __name__ == "__main__":
    main()
