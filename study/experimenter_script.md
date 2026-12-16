# Experimenter script

Read the **quoted** text word for word, in the same calm tone, to every
participant. Don't improvise. Don't comment on the robot, don't smile more in one
session than in the other, and don't hint at what is being tested. If something
goes wrong, follow the rules at the bottom and write it in the session notes.

**Roles (the same for every participant):**
- **Facilitator:** talks to the participant.
- **Operator:** runs the laptop, presses the keys, and fills in
  `session_notes_template.md`. Sits out of the participant's line of sight and out
  of the camera's view.

---

## Before the participant arrives (operator)

1. LM Studio: load `nvidia-nemotron-3-nano-4b` and turn the server on (port 1234).
2. Look up the participant's row in `counterbalancing.csv`.
3. In `advanced_topics_HRI_assignment/`, start the robot with the **session 1
   condition**:
   ```
   python main.py --participant P07 --condition <session1_condition>
   ```
   Check that the console says `SESSION 1 participant=P07 condition=...`.
4. Bring the robot window to the front, centred on the screen. The terminal must not
   be visible to the participant.
5. Put the session 1 order card face down on the table.
6. Make sure nobody is in front of the camera. Once the robot sees a face for about
   a second, it greets.
7. Start a fresh notes sheet.

---

## 1. Welcome and consent (facilitator)

> "Hi, thank you for taking part. Today you'll talk to a robot barista: a robot face
> on this laptop screen. You'll order a drink from it twice, and after each
> conversation you'll fill in a short questionnaire about your impression of the
> robot. There are no right or wrong answers. We are evaluating the robot, not you.
> It takes about twenty minutes. Please read this consent form, and ask me if
> anything is unclear."

Hand over `consent_form.md` (printed). Collect the signed form.

## 2. Pre-questionnaire (facilitator)

> "First, please fill in this short questionnaire about yourself. Your participant
> number is **P07**."

Open the *Background + NARS* form, or hand over the paper version.

## 3. Instructions (facilitator)

> "The robot hears you through the laptop's microphone and answers out loud. Please
> speak normally, in English. When you finish talking, the robot waits a few seconds
> before it answers. That's normal. If it doesn't answer, just repeat yourself.
>
> This card tells you what to order. Please read it now, remember it, and then turn
> it face down. Order just as you would in a café. The conversation is over when the
> robot has confirmed your order. Then I'll let you know."

Let them read the card. Answer only questions about the card's content.

## 4. Session 1

- Seat the participant at the marked spot (60–80 cm from the screen).
- **Operator:** if the robot hasn't greeted within ~2 s of the participant sitting
  down, press **R**. That restarts the same condition and re-arms the greeting.
- **Facilitator** (then moves out of the participant's view):

  > "Whenever you're ready."

- **Stop:** the robot confirms the order, **or** 3 minutes have passed.
  > "Thank you, that's the end of this conversation."
- **Operator:** note the time, whether the order was confirmed, whether it was
  correct, and anything unusual.

## 5. Post-session questionnaire

Move the participant to the questionnaire table, away from the camera.

> "Please answer these questions about the conversation you just had. Your
> participant number is **P07** and this was conversation **1**."

**Operator, meanwhile:**
- Press **B** or **I** to switch to the *session 2 condition*. This also starts a
  new logged session with an empty conversation history.
- Check the console shows `SESSION 2 ... condition=<session2_condition>`.
- Put the session 2 card face down at the robot.

## 6. Session 2

> "Now you'll order a second drink. Please read this card, remember it, and turn it
> face down. Same as before: the conversation is over when the robot has confirmed
> your order."

Seat them, then **"Whenever you're ready."** Use the same stop rule and notes as in
session 1.

## 7. Second post-session questionnaire

> "Please answer the same questions about this second conversation. This was
> conversation **2**."

## 8. Final questions

> "Last, a few short questions comparing the two conversations."

Open the *Final* form.

## 9. Debriefing

> "Thank you. Now I can tell you what we were studying. In one of the two
> conversations, the robot's face showed expressions, like smiling or looking sorry,
> chosen by its language model to match what it was saying. In the other
> conversation, the face stayed neutral. Everything else was identical. We want to
> know whether the expressions change how people see the robot. Please don't tell
> other people who might take part, because it would affect their answers. Do you
> have any questions?"

Then quit the robot with **Esc**. That closes the log.

---

## When something goes wrong

| Problem | What to do |
|---|---|
| Robot doesn't answer after ~10 s | Facilitator: *"Please try saying that again."* (only this sentence). |
| Robot keeps mishearing (3 times in a row) | Let it run until the 3-minute limit; note the transcription errors. |
| LLM server down / robot frozen | Press **R** once (restarts the same condition). If it fails again, end the session and mark it **invalid**. |
| Robot greets someone else / the experimenter | Press **R** once the participant is seated. |
| Participant asks what is being tested | *"I can tell you everything at the end."* |
| Noise or interruption in the room | Note it with the time. Don't restart unless the robot froze. |

Everything that deviates from this script goes in the session notes. Those notes
are data, not noise.
