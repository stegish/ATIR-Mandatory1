#!/usr/bin/env python3
"""
Virtual Robot Face with MAR Detection and FAST Speech Recognition
Ultra-fast streaming speech recognition with real-time transcription feedback.

Study version: one codebase runs both experimental conditions.

    python main.py --participant P01 --condition baseline
    python main.py --participant P01 --condition improved

The ONLY difference between the conditions is whether the LLM-chosen facial
expression is shown on the robot's face (improved) or the face stays neutral
(baseline). Everything else -- prompt, menu, greeting, streaming speech, timing --
is identical, and the LLM produces its expression tag in both conditions; in the
baseline the tag is just logged and not displayed. See CHANGES.md ("Study mode").

Experimenter keys (in the robot window):
    R    restart: clear the conversation and start a new logged session, same condition
    B    switch to the BASELINE condition (also restarts)
    I    switch to the IMPROVED condition (also restarts)
    Esc  quit
"""
import argparse
import asyncio
import functools
import random
import re
import time
import sys
import threading

import pygame

from robot_face_system import RobotFace, RobotState, RobotExpression
from face_detector import FaceDetector
from speech_handler import SpeechDetector
from voice_handler import RobotVoice
from llm_handler import AsyncLLMHandler, LLMResponse
from session_logger import SessionLogger

CONDITIONS = ("baseline", "improved")

# Fixed opening lines spoken the instant a customer is seen, with zero LLM round-trip.
# See CHANGES.md ("Instant canned greeting") for why this is hardcoded instead of generated.
GREETING_LINES = [
    "Hey there, welcome in! What can I get started for you?",
    "Hi! What can I make you today?"
]

# Spoken when the LLM request fails (server down, timeout), so the participant isn't
# left facing a silent robot. Same in both conditions.
FALLBACK_LINE = "Sorry, I didn't quite catch that. Could you say it again?"

# A face must be visible this long before the robot greets (filters out a face
# flickering into view for a frame or two)...
GREET_AFTER_VISIBLE_S = 0.8
# ...and gone this long before the robot treats the next face as a NEW customer
# (forgets the conversation and greets again). Short losses -- the person looking
# down, MediaPipe dropping a frame -- don't count as leaving.
NEW_CUSTOMER_AFTER_LOST_S = 10.0

# A streamed chunk is flushed to speech once sentence-ending punctuation is followed
# by whitespace (confirming it wasn't just a chunk boundary landing on a period, e.g.
# mid-abbreviation) -- see CHANGES.md ("Streaming sentence-by-sentence TTS").
SENTENCE_END_RE = re.compile(r'[.!?]+\s+')

# Silent tag the LLM prefixes each reply with (never spoken -- stripped before TTS),
# choosing which expression the face should show while that reply is spoken. See
# CHANGES.md ("LLM-driven expressions").
TAG_NAMES = "NEUTRAL|HAPPY|APOLOGETIC|SURPRISED|PLAYFUL"
EXPRESSION_TAG_RE = re.compile(r'^\s*\[(' + TAG_NAMES + r')\]\s*', re.IGNORECASE)
# Any bracketed word at the very start -- catches tags the model invented
# (e.g. "[EXCITED]") so they're stripped instead of read aloud.
UNKNOWN_TAG_RE = re.compile(r'^\s*\[([^\]\n]{1,20})\]\s*')
# Known tags anywhere in the text (the model occasionally puts one mid-reply).
ANY_KNOWN_TAG_RE = re.compile(r'\s*\[(' + TAG_NAMES + r')\]\s*', re.IGNORECASE)
# The tag name written bare (no brackets), e.g. "...flat white -- PLAYFUL". Only
# matched in capitals, so ordinary words like "happy" in a sentence are left alone.
BARE_TAG_WORD_RE = re.compile(r'\s*[-\u2013\u2014:]?\s*\b(' + TAG_NAMES + r')\b[.!]?')
# If the buffer starts with "[" but no "]" has arrived after this many characters,
# give up waiting for a tag and treat the reply as untagged.
MAX_TAG_WAIT_CHARS = 30

EXPRESSION_BY_NAME = {
    "NEUTRAL": RobotExpression.NEUTRAL,
    "HAPPY": RobotExpression.HAPPY,
    "APOLOGETIC": RobotExpression.APOLOGETIC,
    "SURPRISED": RobotExpression.SURPRISED,
    "PLAYFUL": RobotExpression.PLAYFUL,
}


class Robot:
    """Manages robot state and responses"""
    robot_face = None
    face_detection = None
    speech_detection = None
    robot_voice = None
    llm_handler = None

    # State tracking
    last_speaking = False
    last_face_visible = False
    mouth_speaking = None
    face_visible = None
    head_x = None
    head_y = None
    mar_value = None
    expression_hint = None

    has_greeted = False

    # Buffer of not-yet-spoken text for the in-progress LLM turn, and whether the
    # mic has already been gated for this turn -- see "Streaming sentence-by-sentence TTS".
    stream_buffer = ""
    turn_speech_started = False

    # Whether this turn's leading expression tag has already been parsed out of
    # stream_buffer (or confirmed absent), so handle_LLM_chunk stops checking once
    # it's known -- see resolveExpressionTag().
    expression_tag_resolved = False
    reply_tag = None

    def __init__(self, condition="improved", participant="test", mic_device="hw:0,7",
                 llm_url="http://localhost:1234/v1", use_camera_hint=False, log_dir="logs"):
        """Initialize all systems."""
        print("Initializing robot")
        self.condition = condition
        self.participant = participant
        self.use_camera_hint = use_camera_hint
        self.session_index = 0

        # Incremented for every new LLM turn and on every reset. Each LLM request
        # carries the id it was started with, and its callbacks are ignored once a
        # newer turn exists -- so a reply still streaming when the experimenter
        # presses R (or when the person speaks again) can't leak into the new turn.
        self.turn_id = 0
        # True from the moment a reply is requested until its last sentence has
        # been handed to the voice -- while True, a gap between two streamed
        # sentences must not reopen the mic or clear the expression.
        self.reply_in_progress = False
        # True while the robot "holds the floor" (mic closed, expression shown).
        self.robot_turn_open = False
        self.turn_requested_at = None
        self.turn_voice_end_at = None

        self.face_visible_since = None
        self.face_lost_since = None

        self.logger = SessionLogger(log_dir)

        self.robot_face = RobotFace()
        self.robot_face.start_animation("idle")
        self.robot_face.on_key = self.handleKey
        self.face_detection = FaceDetector(speaking_threshold=0.04)
        # Default "hw:0,7" = sof-hda-dsp DMIC16kHz (built-in mic array, native 16kHz path)
        # on the development laptop; by name, not index, since ALSA device indices shift
        # as devices connect/disconnect. Pass --mic default to use the system default.
        self.speech_detection = SpeechDetector(device=mic_device)

        self.robot_voice = RobotVoice(
            on_speech_start=self.handleRobotVoiceStarted,
            on_speech_end=self.handleRobotVoiceEnded,
            on_speech_interrupted=self.handleRobotVoiceInterrupted,
        )

        self.llm_handler = AsyncLLMHandler(base_url=llm_url, use_camera_hint=use_camera_hint)
        self.face_detection.start()

        speech_thread = threading.Thread(target=self.start_speech_detection, daemon=True)
        speech_thread.start()
        print("Started background speech detection")

        # Let systems initialize
        time.sleep(1.0)

        self.startSession()

    # ---------- study session control ----------

    def startSession(self):
        """Forget the conversation and start a new logged session (same participant)."""
        self.session_index += 1
        self.resetConversation()
        self.logger.start_session(
            self.participant, self.condition,
            session_index=self.session_index,
            camera_hint=self.use_camera_hint,
        )
        print("\n" + "=" * 60)
        print(f"  SESSION {self.session_index}  participant={self.participant}  "
              f"condition={self.condition.upper()}")
        print("  Keys: R restart | B baseline | I improved | Esc quit")
        print("=" * 60 + "\n")

    def resetConversation(self):
        """Stop talking, forget the conversation, and wait for a (new) customer."""
        self.turn_id += 1  # orphan any LLM reply still streaming
        self.reply_in_progress = False
        self.robot_voice.flush()
        self.llm_handler.clear_history()
        self.stream_buffer = ""
        self.turn_speech_started = False
        self.expression_tag_resolved = False
        self.has_greeted = False
        # Forget when the current face appeared, so a person already in front of the
        # camera is greeted again (after GREET_AFTER_VISIBLE_S) -- the greeting marks
        # the start of the new session.
        self.face_visible_since = None
        self.face_lost_since = None
        self.robot_turn_open = False
        self.robot_face.set_expression(RobotExpression.NEUTRAL)
        self.speech_detection.pause_voice_detection(False)

    def handleKey(self, key):
        if key == pygame.K_r:
            print("⌨️  Restart (same condition)")
            self.startSession()
        elif key == pygame.K_b:
            print("⌨️  Switch to BASELINE")
            self.condition = "baseline"
            self.startSession()
        elif key == pygame.K_i:
            print("⌨️  Switch to IMPROVED")
            self.condition = "improved"
            self.startSession()

    def shutdown(self):
        self.logger.end_session(reason="quit")
        self.face_detection.stop()
        self.speech_detection.stop()
        self.robot_voice.shutdown()
        self.robot_face.shutdown()

    # ---------- the manipulated variable ----------

    def showExpression(self, expression: RobotExpression):
        """
        The independent variable of the study: in the improved condition the face
        shows the expression; in the baseline it always stays neutral. Callers don't
        need to know which condition is running.
        """
        if self.condition == "improved":
            self.robot_face.set_expression(expression)
        else:
            self.robot_face.set_expression(RobotExpression.NEUTRAL)

    # ---------- perception ----------

    def updateFaceRecognitionInfo(self):
        # Get tracking data
        status = self.face_detection.get_status()
        self.mouth_speaking = status['speaking']
        self.face_visible = status['face_visible']
        self.head_x = status['head_x']
        self.head_y = status['head_y']
        self.mar_value = status['mar']
        self.expression_hint = status['expression_hint']

        now = time.monotonic()
        if self.face_visible:
            self.face_lost_since = None
            if self.face_visible_since is None:
                self.face_visible_since = now
                if not self.last_face_visible:
                    print("👤 FACE DETECTED")
                    self.logger.log("face_detected")
            if now - self.face_visible_since >= GREET_AFTER_VISIBLE_S:
                self.greetIfNewCustomer()
        else:
            if self.last_face_visible:
                print("👤 FACE LOST")
                self.logger.log("face_lost")
            self.face_visible_since = None
            if self.face_lost_since is None:
                self.face_lost_since = now
            elif (self.has_greeted
                  and now - self.face_lost_since >= NEW_CUSTOMER_AFTER_LOST_S
                  and not self.robot_voice.is_speaking()):
                print("👋 Customer left -- forgetting the conversation")
                self.logger.log("customer_left")
                self.resetConversation()
        self.last_face_visible = self.face_visible

    def greetIfNewCustomer(self):
        """
        Speak first when a customer arrives, instead of waiting to be spoken to.
        Uses a fixed canned line rather than an LLM call -- see CHANGES.md
        ("Instant canned greeting") for why.
        """
        if self.has_greeted:
            return
        if self.robot_voice.is_speaking() or self.reply_in_progress:
            return
        if self.llm_handler.conversation_history:
            # The customer already started talking before we greeted -- greeting now
            # would be odd, so just consider it done.
            self.has_greeted = True
            return
        self.has_greeted = True
        greeting = random.choice(GREETING_LINES)
        # Record it in the LLM's own history so it knows it already greeted and
        # doesn't re-introduce itself when the customer's first utterance comes in.
        # Stored WITH its tag: the model imitates its own earlier replies, so if the
        # history showed untagged replies it would stop tagging (pilot: only 56% of
        # replies tagged when history was stored without tags).
        self.llm_handler._add_to_history("[customer walked up to the counter]", f"[HAPPY] {greeting}")
        self.logger.log("greeting", text=greeting)
        self.showExpression(RobotExpression.HAPPY)  # a welcome is a happy moment
        self.makeTheRobotSay(greeting)

    def build_expression_context(self):
        """Turn the current camera-derived expression hint into an ephemeral note for the LLM."""
        if not self.use_camera_hint:
            return None
        if not self.face_visible or not self.expression_hint:
            return None
        return f"[camera hint: {self.expression_hint}]"

    async def handle_human_speech_end(self, transcription: str):
        print(f"END: '{transcription}'")
        if transcription:
            if not self.has_greeted:
                self.has_greeted = True  # they spoke first; no greeting now
            self.logger.user_turn(transcription)
            self.processWithLLM(transcription)

    def start_speech_detection(self):
        """this method starts and runs the async voice activity detection in a separate thread"""
        async def speech_loop():
            speech_handler = self.speech_detection

            if not speech_handler.start():
                print("Failed to start speech handler")
                return

            try:
                await speech_handler.listen_with_voice_activity_detection(
                    voice_threshold=-40,
                    silence_timeout=3.0,
                    on_end=self.handle_human_speech_end
                )
            finally:
                speech_handler.stop()

        asyncio.run(speech_loop())

    # ---------- LLM reply streaming ----------

    def processWithLLM(self, utterance):
        self.turn_id += 1
        turn_id = self.turn_id
        self.stream_buffer = ""
        self.turn_speech_started = False
        self.expression_tag_resolved = False
        self.reply_tag = None
        self.reply_in_progress = True
        self.turn_requested_at = time.monotonic()
        # Latency is measured from when the person actually stopped making sound,
        # which is silence_timeout earlier than this callback.
        self.turn_voice_end_at = self.speech_detection.last_voice_time
        self.robot_face.set_expression(RobotExpression.NEUTRAL)  # clear any leftover expression while it thinks
        asyncio.get_event_loop().create_task(self.llm_handler.send_prompt_streaming(
            utterance,
            callback=functools.partial(self.handle_LLM_chunk, turn_id),
            final_callback=functools.partial(self.handle_LLM_complete, turn_id, utterance),
            # History is added in handle_LLM_complete instead, only if the turn is
            # still current (a reply orphaned by a reset must not reach the new session).
            add_to_history=False,
            extra_context=self.build_expression_context()
        ))

    def handle_LLM_chunk(self, turn_id: int, chunk: str):
        if turn_id != self.turn_id:
            return  # stale reply from before a reset / newer turn
        print(chunk, end='', flush=True)
        self.stream_buffer += chunk
        self.resolveExpressionTag()
        if not self.expression_tag_resolved:
            return  # don't speak anything until we know whether the reply starts with a tag

        # Flush every sentence that's already complete; keep any trailing partial
        # sentence in the buffer until either more text or the final callback arrives.
        last_break = 0
        for match in SENTENCE_END_RE.finditer(self.stream_buffer):
            last_break = match.end()
        if last_break > 0:
            ready_text = self.stream_buffer[:last_break].strip()
            self.stream_buffer = self.stream_buffer[last_break:]
            if ready_text:
                self.speakStreamedText(ready_text)

    def handle_LLM_complete(self, turn_id: int, utterance: str, response: LLMResponse):
        if turn_id != self.turn_id:
            print("\n(ignoring stale LLM reply)")
            return
        print(f"\nComplete response received: {response.content}")
        self.resolveExpressionTag(final=True)  # catch it if the whole reply was one tiny chunk
        # Speak whatever's left in the buffer -- e.g. a final sentence with no
        # trailing space, or the whole reply if it never matched a sentence break.
        remaining = self.stream_buffer.strip()
        self.stream_buffer = ""

        if response.success and response.content:
            # Keep the tag in history (see greetIfNewCustomer for why); an untagged
            # reply is stored as [NEUTRAL] so the model always sees itself tagging.
            tagged = f"[{self.reply_tag or 'NEUTRAL'}] {response.content}"
            self.llm_handler._add_to_history(utterance, tagged)
            self.logger.log("robot_reply", text=response.content)
        if not response.success:
            self.logger.log("llm_error", error=response.error)
            self.showExpression(RobotExpression.APOLOGETIC)
            remaining = FALLBACK_LINE
        elif not remaining and not self.turn_speech_started:
            remaining = FALLBACK_LINE  # empty reply -- never leave the person hanging
            self.logger.log("llm_empty_reply")

        self.reply_in_progress = False
        if remaining:
            self.speakStreamedText(remaining)
        self.turn_speech_started = False
        # If everything has already been spoken (the voice went idle while we were
        # still waiting for this callback), close the robot's turn now; otherwise
        # handleRobotVoiceEnded will do it when the last sentence finishes.
        if self.robot_voice.wait_until_idle(timeout=0):
            self.finishRobotTurn()

    def resolveExpressionTag(self, final: bool = False):
        """
        Look for the leading expression tag (e.g. "[HAPPY]") at the start of the
        streamed buffer, strip it out so it's never spoken, and apply it to the face
        immediately -- before the first word of the reply is even spoken. Only tries
        once per turn: as soon as the buffer has content that isn't the start of a
        tag, it's resolved as "no tag" and left alone from then on.
        """
        if self.expression_tag_resolved:
            return
        head = self.stream_buffer.lstrip()
        if not head:
            if final:
                self._setReplyTag(None)
            return
        if not head.startswith('['):
            self._setReplyTag(None)
            return
        match = EXPRESSION_TAG_RE.match(self.stream_buffer)
        if match:
            self.stream_buffer = self.stream_buffer[match.end():]
            self._setReplyTag(match.group(1).upper())
            return
        unknown = UNKNOWN_TAG_RE.match(self.stream_buffer)
        if unknown:
            # A tag we don't have a face for: strip it so it isn't spoken.
            self.stream_buffer = self.stream_buffer[unknown.end():]
            self.logger.log("unknown_tag", tag=unknown.group(1))
            self._setReplyTag(None)
            return
        if final or ']' in head or len(head) > MAX_TAG_WAIT_CHARS:
            self._setReplyTag(None)

    def _setReplyTag(self, name):
        self.expression_tag_resolved = True
        self.reply_tag = name
        self.logger.reply_tag(name)
        if name:
            self.showExpression(EXPRESSION_BY_NAME.get(name, RobotExpression.NEUTRAL))

    def speakStreamedText(self, text: str):
        """
        Queue one sentence of a streaming reply. The first sentence of a turn gates
        the mic (like makeTheRobotSay did) and starts a new speech burst; later
        sentences in the same turn are appended to that same burst instead of
        interrupting it. See CHANGES.md ("Streaming sentence-by-sentence TTS").
        """
        late = ANY_KNOWN_TAG_RE.search(text)
        if late:
            # The model put its tag mid-reply instead of first: still honour it
            # (from here on), and never read it aloud.
            name = late.group(1).upper()
            self.logger.late_tag(name)
            self.showExpression(EXPRESSION_BY_NAME[name])
            text = ANY_KNOWN_TAG_RE.sub(" ", text).strip()
        bare = BARE_TAG_WORD_RE.search(text)
        if bare:
            self.logger.log("bare_tag_word", tag=bare.group(1))
            text = BARE_TAG_WORD_RE.sub("", text).strip()
        if not text:
            return
        if not self.turn_speech_started:
            self.speech_detection.pause_voice_detection(True)
            self.turn_speech_started = True
            self.robot_turn_open = True
            now = time.monotonic()
            self.logger.log(
                "robot_speech_queued",
                since_request_s=round(now - self.turn_requested_at, 3) if self.turn_requested_at else None,
            )
            if self.turn_voice_end_at is not None:
                self.logger.response_latency(now - self.turn_voice_end_at)
        self.robot_voice.enqueue(text)

    def makeTheRobotSay(self, utterance):
        if not utterance:
            return
        # Close the microphone gate before audio playback can begin. The voice
        # callbacks keep it closed for the complete queued speech burst.
        self.speech_detection.pause_voice_detection(True)
        self.robot_turn_open = True
        self.robot_voice.speak(utterance)

    # ---------- voice callbacks ----------

    def finishRobotTurn(self):
        """The robot has finished speaking a whole reply: give the floor back."""
        if not self.robot_turn_open:
            return
        self.robot_turn_open = False
        print("\n unpausing speech recognition \n")
        self.speech_detection.pause_voice_detection(False)
        # This reply's expression only applies while it's being spoken.
        self.robot_face.set_expression(RobotExpression.NEUTRAL)
        self.logger.log("robot_turn_end")

    def handleRobotVoiceEnded(self):
        if self.reply_in_progress:
            # The voice ran out of queued sentences but the LLM is still generating
            # more of this reply: keep the mic closed and the expression showing.
            return
        self.finishRobotTurn()

    def handleRobotVoiceStarted(self, text):
        # Pause transcription so the robot does not transcribe itself.
        print("\n pausing speech recognition \n")
        self.speech_detection.pause_voice_detection(True)

    def handleRobotVoiceInterrupted(self):
        print("\n speech interrupted \n")
        if self.reply_in_progress:
            return
        self.finishRobotTurn()

    # ---------- face ----------

    def reactWithRobotFace(self):
        self.robot_face.loop()

        if self.robot_voice.is_speaking():
            self.robot_face.set_state(RobotState.SPEAKING)
        else:
            self.robot_face.set_state(RobotState.IDLE)

    def run_loop(self):
        """Main loop"""
        try:
            while self.robot_face.handle_events():
                self.updateFaceRecognitionInfo()
                self.reactWithRobotFace()

        except KeyboardInterrupt:
            print("\n🛑 Shutdown requested...")
        except Exception as e:
            print(f"\n❌ Error in main loop: {e}")
            import traceback
            traceback.print_exc()

        self.shutdown()


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Robot barista (HRI study build)")
    parser.add_argument("--participant", default="test",
                        help="Participant ID written into the logs, e.g. P01 (default: test)")
    parser.add_argument("--condition", choices=CONDITIONS, default="improved",
                        help="baseline = neutral face, improved = LLM-chosen expressions")
    parser.add_argument("--mic", default="hw:0,7",
                        help="Input device name/index for sounddevice, or 'default' "
                             "for the system default (default: hw:0,7)")
    parser.add_argument("--list-mics", action="store_true",
                        help="List audio devices and exit")
    parser.add_argument("--llm-url", default="http://localhost:1234/v1",
                        help="OpenAI-compatible LLM server (LM Studio) base URL")
    parser.add_argument("--camera-hint", action="store_true",
                        help="Feed the camera expression hint to the LLM (off in the study)")
    parser.add_argument("--log-dir", default="logs", help="Where session logs are written")
    return parser.parse_args(argv)


def main():
    """Main entry point."""
    args = parse_args()
    if args.list_mics:
        import sounddevice as sd
        print(sd.query_devices())
        return 0
    mic = None if args.mic == "default" else args.mic
    if isinstance(mic, str) and mic.isdigit():
        mic = int(mic)
    robot = Robot(
        condition=args.condition,
        participant=args.participant,
        mic_device=mic,
        llm_url=args.llm_url,
        use_camera_hint=args.camera_hint,
        log_dir=args.log_dir,
    )
    robot.run_loop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
