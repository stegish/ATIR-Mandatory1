# Findings of the simulated study (for the final report)

> All results below come from **12 simulated participants (LLM agents playing
> personas)**, not people. Report them as such. Method: `../../README.md` (section "Changes after the pilot") and the pilot participant kit in `../participant_kit/`.
> Full statistics: `analysis/results_simulated_pilot_v1/summary.md` (all 12) and
> `analysis/results_simulated_pilot_v1_sensitivity/summary.md` (without the 3 participants
> whose order was confirmed wrongly).

## Setup in one paragraph

Each simulated participant was an independent LLM agent with a written persona (age
20–63, 6 women, 5 men, 1 non-binary; robotics student, psychology exchange student,
finance-office clerk, PhD engineer, jokey software student, shy non-native speaker,
UX researcher, teacher, barista-engineer, ethics-minded philosophy student, hurried
postdoc, retired nurse). Agents were blind to the hypotheses and the manipulation.
They followed the protocol through a harness that runs the robot's real LLM
(nemotron-3-nano-4b, same prompt) and the real `main.py` logic. Speech was replaced
by text, and the face by a rendered screenshot of the robot's real face for each
reply. Conditions and cards were assigned from `counterbalancing.csv` (P01–P12, 6
baseline-first, 6 improved-first). All 24 sessions ended with a robot confirmation
(median 2 user turns, 45 s on the virtual clock).

## Questionnaires (N = 12)

| Scale | Baseline M (SD) | Improved M (SD) | Median diff | p (Holm) | r_rb |
|---|---|---|---|---|---|
| Anthropomorphism | 2.35 (0.24) | 2.93 (0.41) | +0.50 | .004 | 1.00 |
| Animacy | 2.83 (0.28) | 3.47 (0.32) | +0.50 | .002 | 1.00 |
| Likeability | 3.85 (0.35) | 4.18 (0.56) | +0.20 | .004 | 1.00 |
| Perceived Intelligence | 3.38 (0.55) | 3.45 (0.44) | 0.00 | .961 | −0.06 |
| Perceived Safety | 3.94 (0.24) | 3.61 (0.24) | −0.33 | .004 | −0.96 |

- **H1 (Anthropomorphism, Animacy) and H2 (Likeability):** higher in the improved
  condition for (almost) every simulated participant. **H3 (Intelligence):** no
  difference. In the sensitivity analysis (N = 9) it even leans lower in improved
  (median −0.20, p = .062).
- **Perceived Safety went down, against the "no difference" expectation.** The whole
  drop comes from one item, *Still–Surprised* (baseline 1.92 → improved 2.92, before
  reverse-coding). *Anxious–Relaxed* (3.83 vs 3.92) and *Calm–Agitated* didn't move.
  The participants rated **the robot** as more "surprised", which is literally true:
  the improved face has raised brows and a SURPRISED expression. They did not rate
  themselves as less safe. This is a validity problem of the Safety items in an
  expression study: the form says "rate your impression of the robot", but the
  Safety items are meant to capture the participant's own state. Worth discussing
  in the report, and worth fixing in the form for a real study.
- **Order effects:** none of the order or period checks was significant (all p ≥ .07).
- **Robustness:** without P02, P08 and P11 (wrong confirmations, all in the baseline,
  see below) Anthropomorphism, Animacy, Likeability and Safety stay significant
  after Holm correction (N = 9).

**Manipulation check.** The face was noticed: *face changed* 2.42 vs 4.75, *showed
emotions* 2.08 vs 4.25 (both p < .001). *Matched what it said* was only 3.00 vs 3.67.
All 12 noticed a difference between the conversations, and in the debriefing all 12
correctly named the expressive one (most "90–100 % sure"). This is likely stronger
than with people: the agents saw one still image per reply and looked at it.

**Task items** (ease, understood): no difference (p ≥ .50), ceiling-high (4.2–4.8).

**Preference:** improved 9, baseline 2, none 1 (binomial p = .065).

## What the robot did (logs, 24 sessions, 50 replies)

- **Tag compliance 100 %** (50/50 replies tagged). Tag mix: PLAYFUL 23, APOLOGETIC 19,
  SURPRISED 4, HAPPY 3, NEUTRAL 1. The mix was similar in both conditions, as it should be.
- **Off-menu question** (pumpkin spice / matcha): APOLOGETIC 18/24, SURPRISED 4/24.
- **Order confirmation** was tagged PLAYFUL in 23/24 sessions (once only by phrase, with HAPPY).
- **3/24 confirmations were wrong:**
  - P02 s2: the question "do you have matcha latte?" was taken as an order, and the
    robot confirmed a matcha latte (not on the menu) "with an extra shot on the house".
  - P08 s2: it added an extra shot nobody ordered.
  - P11 s1: it confirmed before the participant had said the extra (no "anything else?").

  All three happened to fall in the baseline. The LLM is the same in both conditions,
  so this is chance, but it inflates the baseline–improved difference on the
  competence and task items. Hence the sensitivity analysis.
- The robot **asked about extras before confirming in only 1/24 sessions**. The prompt
  requires it, but most participants gave the whole order in one sentence anyway.
- **Invented items or claims in 6/24 sessions**, although the prompt forbids it:
  "green tea latte", "lavender cold brew", "cinnamon syrup"/"cinnamon latte", "matcha
  is our bestseller", "our regulars love the oat milk flat white", "matcha is ground
  into a paste". The substitutes it offered were often odd (mocha for pumpkin spice in
  6 of 12 card-A sessions; oat latte or mocha for matcha).
- **Response latency:** median 6.5 s (5.8–7.9) from the end of speech, i.e. 3 s silence
  timeout + 0.4 s ASR (estimated) + ~3 s LLM. Equal in both conditions.
- Small talk and jokes were mostly ignored (P02, P05, P08).

## What the participants said (debriefing interviews and notes)

1. **Expressions made the robot more alive and (for 11 of 12) warmer, never more
   competent.** All 12 called the expressive session livelier. Nobody said it seemed
   more competent, and most said explicitly that it didn't. *"Round 2 felt like it had a personality, round 1 felt like a
   vending machine that talks. Not more competent though"* (P05). *"Competence for me
   is: did I get the right coffee, fast"* (P11).
2. **The APOLOGETIC face on "sorry, we don't have it" fit best.** It was the expression
   most often named as matching the words: *"it matched the words and softened the
   no"* (P07). *"I was nervous, and the smile made me feel it is friendly, not judging
   me"* (P06, shy non-native speaker).
3. **The PLAYFUL wink with the tongue on the confirmation fit worst.** All 12 commented
   on it, and nearly all found it too much, childish or random for "your latte is
   coming up" (P02 only mildly: "a little bit random"; P06 "strange, but funny"). This argues for a calmer confirmation expression
   (e.g. HAPPY) instead of PLAYFUL.
4. **Expressions can backfire for some users.** P10 (ethics-minded) found the blushing
   *"staged"* and *"trying to charm me"*. She trusted the robot less and preferred the
   neutral session. P01 (robotics student) felt that a cute face combined with a
   made-up fact made the error worse. P03 (sceptic) had no preference.
5. **The wait was the most common complaint** (11 of 12 named it as the thing to change). Two participants (P06, P07)
   independently suggested showing a "listening/thinking" state on the face during the
   pause. Others suggested asking "anything else?" and reading the order back before
   finalising (P02, P08, P11).
6. **The talking mouth looks smile-like in the neutral condition** (P01, P07, P09, P11).
   The mouth sprites include open and curved shapes, so the "neutral" face isn't fully
   neutral, which shrinks the contrast between conditions. This is true of the real
   robot too.

## What the simulation can and can't support

- It **can** support claims about the system and the procedure: the manipulation is
  visible, the tags work, the counterbalancing and analysis pipeline run end to end,
  the 4B model makes specific ordering mistakes, the PLAYFUL face is a poor fit for
  confirmations, and the Safety item *Still–Surprised* is ambiguous for this
  manipulation.
- It **can't** support claims about how people perceive the robot. The effect sizes
  (r_rb = 1.00) are far larger than real HRI studies typically find. LLM agents are
  consistent, attentive to the snapshots, and share one model's priors.
- The agents' own simulation notes agree. Their confidence that a real person would
  answer similarly was "moderate" to "fairly high", more for the direction than for
  the size of the differences. Half of them (P01, P03, P04, P06, P09, P11) flagged
  that a clean still snapshot per reply makes the expression far easier to notice than
  a live face glanced at while talking. Several noted that without speech-recognition
  errors ordering was easier than it would be for a real participant.
