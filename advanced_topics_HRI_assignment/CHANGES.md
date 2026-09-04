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
