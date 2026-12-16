# Changes

Log of every feature/behavior change made to the robot barista, in order. Each entry
says what problem it addresses, what was changed, and where.

---

## 1. Barista persona and order-taking (system prompt)

**Problem:** The robot had no idea it was a barista. The system prompt in
`llm_handler.py` was a placeholder (`"You are a funny Barista... Answer only with
emoji"`) that couldn't take an order or hold a normal conversation.

**Change:** Rewrote `AsyncLLMHandler.instructions` in `llm_handler.py` (the system
message sent on every request) to define the robot as "Marble", a barista that:
- asks for drink type / size / milk / extras it doesn't have yet, then confirms the
  order back in one short line;
- can also just chat, since not every customer orders immediately;
- greets a customer first if it hasn't spoken yet, rather than waiting to be spoken to;
- stays in character (no "I'm an AI" breaks);
- keeps replies to 1-2 sentences, since output is spoken aloud, not read.

**Files:** `llm_handler.py`

---

## 2. Facial-expression hint fed to the LLM

**Problem:** The camera pipeline (`face_detector.py`) only tracked mouth-open-ness
(for speaking detection), head position, and face visibility -- no signal about the
customer's expression existed anywhere in the system. The goal was to let the *LLM*
decide how to react to a customer's mood (happy/annoyed/etc.), rather than hand-coding
emotion categories in Python.

**Change:**
- Added two geometry heuristics in `face_detector.py`, computed each frame from the
  MediaPipe FaceMesh landmarks already being read:
  - `calculate_mouth_curvature()` -- mouth-corner height vs. mouth center, normalized
    by mouth width. Positive = corners raised (smile-like), negative = corners
    lowered (frown-like).
  - `calculate_brow_height()` -- eyebrow-to-eye gap, normalized by face width, tracked
    against a **rolling 10s personal baseline** (`brow_baseline_buffer`) so "raised" /
    "lowered" is relative to that person's own resting face, not an absolute number.
  - `build_expression_hint()` turns those two numbers into a short string, e.g.
    `"mouth corners raised (possible smile)"`, or `"neutral expression"`. Exposed via
    `get_expression_hint()` / `get_status()['expression_hint']`.
- **Important:** this is a coarse heuristic, not a trained emotion classifier. The
  thresholds (`0.06` curvature, `0.15` relative brow change) are starting guesses and
  will likely need tuning once tested on camera.
- Added `extra_context` parameter to `AsyncLLMHandler._build_messages()` /
  `send_prompt()` / `send_prompt_streaming()` in `llm_handler.py`: an ephemeral system
  note inserted right before the new user turn, *not* saved into conversation history
  (it describes the customer's current state, not something they said).
- `main.py` builds this note each turn via `build_expression_context()` -> e.g.
  `"[camera hint: mouth corners raised (possible smile)]"` -- and passes it as
  `extra_context` into every `send_prompt_streaming()` call.
- The system prompt (`llm_handler.py`) tells the LLM how to use it: treat it as a soft
  signal alongside what the customer actually says, adjust tone accordingly (warmer if
  smile-like, more patient if frown/furrowed-brow-like), and never mention the hint,
  the camera, or "reading their face" out loud.

**Note on scope:** the robot's on-screen face (`robot_face_system.py`) only has
`IDLE / SPEAKING / BLINKING / LISTENING` sprite states -- there's no "happy / angry /
sad" sprite art. So right now "the LLM decides the mood" only changes *what it says
and how*, not the robot's visual expression. Adding real visual emotion states would
need new sprite frames.

**Files:** `face_detector.py`, `llm_handler.py`, `main.py`

---

## 3. Robot speaks first (proactive greeting on face detection)

**Problem:** The robot only ever responded after the human finished speaking. It
never initiated -- a customer had to know to talk first.

**Change:** `updateFaceRecognitionInfo()` in `main.py` now detects the
not-visible -> visible transition (a customer stepping up) and calls
`greetIfNewCustomer()`, which triggers a greeting. `has_greeted` resets to `False`
when the face is lost again, so a new customer gets greeted too. Guarded so it won't
fire again mid-conversation or while the robot is already talking.

Implementation note: `greetIfNewCustomer()` runs on the main (pygame) thread, but the
LLM call has to happen on the speech thread's asyncio event loop. `start_speech_detection()`
now captures that loop into `self.event_loop` as soon as it starts, so the greeting can
be scheduled onto it via `asyncio.run_coroutine_threadsafe()`.

**Files:** `main.py`

*(Superseded by #4 below -- the greeting is no longer an LLM call.)*

---

## 4. Instant canned greeting (replaces LLM-generated greeting)

**Problem:** Even a short LLM call has network + inference latency (at minimum a few
hundred ms to a few seconds on the local model). Making the customer wait for a
generated greeting defeats the point of "speaking first" -- the whole value of
greeting immediately is that it happens *immediately*.

**Change:** `greetIfNewCustomer()` in `main.py` no longer calls the LLM. It picks a
random line from a fixed `GREETING_LINES` list and speaks it directly via
`makeTheRobotSay()` -- zero round-trip. The line is still recorded into the LLM's own
conversation history (`llm_handler._add_to_history(...)`) so that when the customer's
first real utterance comes in, the model knows it already greeted and won't
re-introduce itself. The system prompt in `llm_handler.py` was updated accordingly
("You've already greeted the customer... don't greet again"). The now-unused
`event_loop`/`asyncio.run_coroutine_threadsafe` plumbing from #3 was removed along
with it.

**Tuning:** add/edit lines in `GREETING_LINES` at the top of `main.py` for variety.

**Files:** `main.py`, `llm_handler.py`

---

## 5. Streaming sentence-by-sentence TTS (talk before the full reply is ready)

**Problem:** `handle_LLM_complete()` used to wait for the *entire* LLM response before
calling `makeTheRobotSay()` once. But `handle_LLM_chunk()` already receives the reply
token-by-token as it streams -- that latency (however long the full reply takes to
generate) was being thrown away instead of used to start speaking sooner.

**Change:**
- `handle_LLM_chunk()` in `main.py` now appends each incoming chunk to
  `self.stream_buffer` and checks it against `SENTENCE_END_RE` (`[.!?]+\s+` -- a
  sentence-ending punctuation mark followed by actual whitespace, so a chunk boundary
  that happens to land on a period, e.g. mid-abbreviation, doesn't cause a false
  split). Every time a complete sentence is found, it's pulled out of the buffer and
  handed to `speakStreamedText()` immediately; any trailing partial sentence stays
  buffered until more text (or the end of the turn) arrives.
- `speakStreamedText()` uses `RobotVoice.enqueue()` (not `.speak()`), which appends to
  the same speech "burst" instead of interrupting whatever's currently queued/playing
  -- so sentence 2 plays right after sentence 1 instead of cutting it off.
  `RobotVoice` already supported this multi-enqueue burst pattern; it just wasn't
  being used.
- The **first** sentence of a turn gates the microphone
  (`speech_detection.pause_voice_detection(True)`), same as `makeTheRobotSay()` did
  before; later sentences in the same turn don't re-gate it. The mic re-opens
  automatically once the whole burst finishes playing (existing
  `handleRobotVoiceEnded` callback -- unchanged).
- `handle_LLM_complete()` no longer re-speaks the full response (that would have
  replayed everything already spoken). It only flushes whatever's left in
  `stream_buffer` (e.g. the final sentence, which may not be followed by whitespace)
  and resets `stream_buffer` / `turn_speech_started` for the next turn.
- `processWithLLM()` resets `stream_buffer` / `turn_speech_started` at the start of
  each new turn, in case anything was left over from a prior interrupted turn.

**Files:** `main.py`

---

## 6. Shorter `max_tokens` (faster generation)

**Problem:** `max_tokens` was 600, sized for a general chatty assistant. This persona
is instructed to reply in 1-2 sentences (see #1) and speech output makes long replies
actively worse, not better -- but the model could still generate up to 600 tokens
before stopping, adding latency for no benefit.

**Change:** Lowered `max_tokens` from `600` to `150` in both `send_prompt()` and
`send_prompt_streaming()` payloads in `llm_handler.py`. Still enough headroom for a
couple of sentences plus an order confirmation, but caps worst-case generation time.

**Files:** `llm_handler.py`

---

## 7. Explicit "no emoji" instruction

**Problem:** Nothing in the prompt ruled out emoji in replies. Since the reply is
read aloud by the TTS voice, an emoji character would either be silently dropped or
read out as a garbled word -- either way, wrong for spoken output.

**Change:** Added a line to the `STYLE` section of the system prompt in
`llm_handler.py` telling the model not to use emoji, with the reason (TTS reads them
out badly) so the instruction makes sense in context.

**Files:** `llm_handler.py`

---

## 8. `.gitignore` and untrack build artifacts

**Problem:** `__pycache__/*.pyc` (compiled bytecode) and `.DS_Store` (a macOS Finder
metadata file) had been committed into the repo. Both regenerate automatically and
differ per machine/Python version, so every run of the robot was showing up as noisy
"modified" diffs unrelated to any real code change.

**Change:** Added a repo-root `.gitignore` covering Python artifacts
(`__pycache__/`, `*.pyc`, caches), virtual environments, `.env` files, OS junk
(`.DS_Store`, `Thumbs.db`), and common editor folders. Ran
`git rm -r --cached` on the already-tracked `__pycache__/` and `.DS_Store` so they
stop showing up in `git status` going forward -- the files themselves are untouched
on disk, just no longer tracked.

**Files:** `.gitignore` (new), removes tracking of
`advanced_topics_HRI_assignment/__pycache__/*`, `advanced_topics_HRI_assignment/.DS_Store`

---

## 9. Tongue-out face on order completion

**Problem:** No feedback marked the moment an order was actually finalized -- the
robot just kept its normal idle/speaking face throughout.

**Change:**
- **Signal from the LLM, without speaking it:** the system prompt (`llm_handler.py`)
  now tells the model that, on the exact reply where it confirms a finished order
  (and only that reply), it should append `[ORDER_COMPLETE]` by itself at the very
  end -- described as a silent signal, never spoken to the customer. `main.py`'s
  `consumeOrderCompleteMarker()` strips that literal string out of `stream_buffer`
  the moment it appears (checked in `handle_LLM_chunk`, with a defensive re-check in
  `handle_LLM_complete`), so it's never sent to the TTS voice, and sets
  `order_completed_pending = True`. `_sanitize_assistant()` in `llm_handler.py` also
  strips it from the text stored into conversation history, so it doesn't linger
  there across turns either.
- **Timing:** the face doesn't flip the instant the marker is seen (that could be
  mid-sentence, before the confirmation has even been spoken) -- it fires in
  `handleRobotVoiceEnded()`, once the whole confirmation reply has finished playing,
  via a `playful_until` timestamp (`PLAYFUL_FACE_SECONDS = 3.0`).
  `reactWithRobotFace()` checks that window before its normal speaking/idle logic, so
  the playful face has priority for those 3 seconds without fighting the per-frame
  state updates.
- **The face itself:** there's no sprite art for a tongue-out expression (the sprite
  sheets only cover blink/talk/listen frames), so `robot_face_system.py` draws one
  directly with pygame primitives instead of needing new image assets. Added
  `RobotState.PLAYFUL`, a static `"playful"` animation entry (reuses the idle base
  frame), and `RobotFace.draw_tongue()`, called from `draw()` when in that state: a
  rounded-rectangle "tongue" in pink, with a thin darker center line for texture,
  positioned hanging below the mouth sprite.

**Tuning:** `PLAYFUL_FACE_SECONDS` in `main.py` controls how long the face holds;
tongue color/size/shape are the literals at the top of `draw_tongue()` in
`robot_face_system.py`.

**Files:** `main.py`, `llm_handler.py`, `robot_face_system.py`

*(Generalized by #10 below -- `ORDER_COMPLETE_MARKER` and `RobotState.PLAYFUL` no
longer exist; `draw_tongue()` itself is reused, just triggered by the general
expression-tag system instead of a dedicated marker.)*

---

## 10. LLM-driven expressions (generalizes #9)

**Problem:** The tongue-out face from #9 was a one-off special case -- only order
completion could change the face, hardcoded by main.py's own logic. The face wasn't
actually controlled by the LLM at all, and there was no way for the robot's
expression to reflect the tone of what it's saying more generally.

**Change:** Replaced the single-purpose `ORDER_COMPLETE_MARKER` mechanism with a
general per-reply expression tag, and made expression fully independent of the
animation state machine so the mouth can keep talking/idling normally while a
different expression is layered on top:

- **`robot_face_system.py`:** split "state" and "expression" into two independent
  concepts. `RobotState` goes back to its original 4 values (`IDLE`/`SPEAKING`/
  `BLINKING`/`LISTENING`) and still governs which sprite animation plays. A new
  `RobotExpression` enum (`NEUTRAL`/`HAPPY`/`APOLOGETIC`/`SURPRISED`/`PLAYFUL`) is a
  separate overlay drawn on top via `RobotFace.set_expression()` +
  `draw_expression_overlay()`, called every frame regardless of what `RobotState` is
  doing. `PLAYFUL` reuses the tongue from #9 (`draw_tongue()`); `HAPPY` and
  `APOLOGETIC` are drawn with `draw_mouth_curve()` -- a simple parabola polyline
  under the mouth sprite, curling up (smile) or down (frown); `SURPRISED` is
  `draw_surprise_rings()`, a wide-eyed highlight ring around the eyes. All plain
  pygame primitives, since none of these have sprite art either.
- **`llm_handler.py`:** the system prompt now has an `EXPRESSION TAG` section (placed
  right after the persona intro, before anything else) requiring *every* reply to
  start with exactly one tag -- `[NEUTRAL]`, `[HAPPY]`, `[APOLOGETIC]`, `[SURPRISED]`,
  or `[PLAYFUL]` -- chosen by the tone of that specific reply (`[PLAYFUL]` is reserved
  for the order-confirmation line specifically, same as #9). `_sanitize_assistant()`
  strips a leading tag from text before it's stored into history.
- **`main.py`:** `EXPRESSION_TAG_RE` matches the tag at the very start of
  `stream_buffer`. `resolveExpressionTag()` runs on every incoming chunk (via
  `handle_LLM_chunk`) until the tag is found and stripped (or the buffer's first
  character isn't `[`, meaning there's no tag this turn) -- applied via
  `applyExpression()` immediately, before the first word is even spoken, so the
  expression is live for the whole reply. `processWithLLM()` resets to `NEUTRAL` the
  moment a new turn starts (clearing whatever the previous reply left showing), and
  `handleRobotVoiceEnded()`/`handleRobotVoiceInterrupted()` reset back to `NEUTRAL`
  once that reply finishes (or is cut off) speaking -- so each reply's expression only
  shows while it's actually being said. The canned greeting (#4) also sets `HAPPY`
  directly, no LLM call needed for that one.

**Tuning:** curve/ring colors and sizes are the literals inside `draw_mouth_curve()` /
`draw_surprise_rings()` / `draw_tongue()` in `robot_face_system.py`. Add more
expressions by extending `RobotExpression`, `EXPRESSION_TAG_RE` /
`EXPRESSION_BY_NAME` in `main.py`, the mirrored regex in `llm_handler.py`, the prompt
list, and a new branch in `draw_expression_overlay()`.

**Files:** `main.py`, `llm_handler.py`, `robot_face_system.py`

---

## 11. Study mode: one codebase, two conditions

**Problem:** The assignment needs a within-subjects comparison of a baseline and an
improved robot, but the improved version differed from the original in many ways at
once (prompt, streaming, greeting, camera hint, expressions), so any difference in the
questionnaires couldn't be attributed to one change. There was also no way to reset
the robot between participants (the LLM history carried over), the greeting could
re-fire mid-conversation when the face tracker dropped a frame, and nothing was logged.

**Change:**
- **Independent variable = facial expression only.** `python main.py --participant P01
  --condition baseline|improved`. Both conditions use the *same* prompt, menu, canned
  greeting, streaming speech and timing; the LLM writes its expression tag in both.
  `Robot.showExpression()` is the single switch: in `improved` the face shows the tag,
  in `baseline` it always stays neutral (the tag is still logged).
- **Camera hint off by default** (`--camera-hint` to enable): it is an untuned heuristic
  and changes what the robot *says*, which would confound the manipulation. Its prompt
  section is only included when enabled (`AsyncLLMHandler(use_camera_hint=...)`).
- **Experimenter keys** in the robot window: `R` restart (new session, history
  cleared), `B` / `I` switch to baseline / improved (also restart), `Esc` quit.
  Implemented via a new `RobotFace.on_key` hook.
- **Stale replies ignored:** each LLM turn carries a `turn_id`; chunks/completions from
  an older turn (e.g. still streaming when `R` is pressed) are dropped and never reach
  the history of the new session. History is now written by `main.py` only for the
  current turn (`add_to_history=False` on the request).
- **No mid-reply floor handover:** with streaming, the voice could run out of queued
  sentences while the LLM was still generating, which reopened the mic and cleared the
  expression between sentences. `reply_in_progress` / `finishRobotTurn()` now keep the
  mic closed and the expression shown until the whole reply has been spoken.
- **Greeting debounce:** greet once a face has been visible for 0.8 s; treat the next
  face as a new customer (forget the conversation, greet again) only after 10 s with no
  face. `R`/`B`/`I` also re-arm the greeting, so it marks the start of each session.
- **Robust tag handling:** unknown bracketed tags (`[EXCITED]`) are stripped, tags that
  appear mid-reply are still applied and never spoken, a bare tag word
  (`"... -- PLAYFUL"`) is removed before TTS, and nothing is spoken until it is known
  whether the reply starts with a tag.
- **Tags kept in history.** Pilot (34 scripted replies, local nemotron-3-nano-4b): when
  history stored replies *without* tags, the model imitated itself and only 19/34
  replies were tagged (the first reply of a conversation always, later ones rarely).
  Storing each reply with its tag (untagged ones as `[NEUTRAL]`, the canned greeting as
  `[HAPPY]`) raised this to 34/34.
- **Fixed menu in the prompt**, so the robot offers the same items in every session
  instead of inventing them, plus a stricter rule for when to confirm the order.
- **Fallback line** ("Sorry, I didn't quite catch that...") if the LLM request fails or
  returns nothing, identical in both conditions.
- **Session logs** (`session_logger.py`): one JSONL file per participant x condition in
  `logs/` (git-ignored: contains transcripts). Logs user utterances, replies, tag per
  reply, response latency (from the last audio block above the voice threshold --
  `SpeechDetector.last_voice_time`, new -- to the moment the first sentence is queued
  for speech), greeting, face found/lost, errors, and a summary at session end.
- **Mic and LLM URL configurable**: `--mic` (`default` = system default, `--list-mics`
  to see devices), `--llm-url`.

**Files:** `main.py`, `llm_handler.py`, `robot_face_system.py`, `speech_handler.py`,
`session_logger.py` (new), `.gitignore`

---

## 12. LED-grid expressions (replaces the overlays from #9/#10)

**Problem:** The overlays from #10 were thin coloured lines and an ellipse drawn
outside the face (a yellow parabola under the mouth for HAPPY, a large ring around
both eyes for SURPRISED, a smooth pink rectangle for the tongue). They didn't match the
LED-matrix look of the sprites and were easy to miss -- a problem since the expression
is now the experiment's manipulation.

**Change:** `robot_face_system.py` draws expressions as lit/unlit cells on the
sprites' own LED grid (7 px cells, 10 px pitch, scaled by `face_scale`), in the
sprites' colour with the same glow:
- HAPPY: eyes become upward arcs (smiling, squinting eyes) + pink cheek cells
- APOLOGETIC: worried eyebrows (inner ends raised) + drooping outer eye corners
- SURPRISED: raised arched eyebrows + wider eyes
- PLAYFUL: wink (right eye as an arc) + a small pink tongue under the mouth

The mouth sprite is left untouched so the talking animation keeps running while an
expression is shown. Grid positions are the class constants `LEFT_EYE_COLS`,
`RIGHT_EYE_COLS`, `EYE_ROWS`, `MOUTH_COLS`, `MOUTH_ROWS`.

**Files:** `robot_face_system.py`
