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
