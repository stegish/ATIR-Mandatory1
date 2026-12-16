# Study protocol: LLM-driven facial expressions on a robot barista

This file fixes the study design **before** data collection, so the report can
describe exactly what was planned and flag anything that deviated from it.

## Research question

Does a screen-based robot barista that shows a facial expression matching the tone
of each spoken reply (chosen by its language model) change how people perceive it,
compared to the same robot with a neutral face?

## Variables

| | |
|---|---|
| **Independent variable** | Facial expression, two levels (within-subjects).<br>**Baseline:** the face always stays neutral (it still blinks and moves its mouth while talking).<br>**Improved:** while it speaks a reply, the face shows the expression the LLM chose for that reply (happy, apologetic, surprised, playful, or neutral). |
| **Constant across conditions** | The LLM (nvidia-nemotron-3-nano-4b, local), its system prompt and menu, the canned greeting, sentence-by-sentence streamed speech, the TTS voice, the 3 s end-of-speech silence timeout, the hardware, and the room. The LLM writes an expression tag in **both** conditions; in the baseline the tag is logged but not shown. |
| **Constructs → dependent variables** | Anthropomorphism, Animacy, Likeability, Perceived Intelligence, Perceived Safety → Godspeed scale scores (mean of the items, 1–5). |
| **Manipulation check** | 3 Likert items on whether the face changed, matched the speech, and showed emotions. |
| **Secondary measures** | Perceived ease of ordering and of being understood (2 Likert items). From the logs: interaction duration, number of user turns, response latency, and whether the order was confirmed. Final preference and whether a difference was noticed. |
| **Covariates / background** | Age, gender, field of study, comfort with English, use of AI chatbots and voice assistants, experience with robots and programming, NARS (3 subscales). |

## Hypotheses

- **H1:** Anthropomorphism and Animacy are rated higher in the improved condition
  than in the baseline. (Expressive faces add human-like, "alive" cues.)
- **H2:** Likeability is rated higher in the improved condition.
- **H3 (exploratory):** Perceived Intelligence is higher in the improved condition,
  because expressions that fit the reply suggest the robot understands the situation.
- **No difference expected:** Perceived Safety, ease of ordering, response latency.
  The conversation pipeline is identical, so a difference here would point to a
  confound (e.g. order effects) rather than to the faces.

## Design

- Within-subjects, two sessions per participant, one per condition.
- **Counterbalanced:** the order of conditions (baseline first / improved first) is
  crossed with the order of two equivalent order cards (A first / B first), giving
  four cells assigned in rotation (`counterbalancing.csv`). Recruit a multiple of 4
  participants (target: 12–16).
- Participants are told they will "order a drink twice". The conditions are never
  named and the face is never mentioned before the debriefing.

## Task

Each session, the participant orders the drink on an order card (`order_cards.md`).
Both cards have the same structure: one drink, a size, a milk, one extra, plus one
question about an item that is **not** on the menu. That question gives the LLM a
natural reason to use more than the happy/playful expressions. A session ends when
the robot confirms the order, or after 3 minutes.

## Setting

- The same quiet room, laptop, chair position (60–80 cm from the screen, face level
  with the camera), and lighting (light source in front of the participant, not
  behind) for everyone.
- Two experimenters with fixed roles for every participant:
  - **Facilitator:** reads the script and handles the questionnaires.
  - **Operator:** runs the laptop and takes notes, sitting outside the participant's
    line of sight and out of the camera's view.

## Procedure (≈ 20–25 min)

1. Welcome and informed consent (`consent_form.md`).
2. Pre-questionnaire: background and NARS.
3. Standard instructions (`experimenter_script.md`).
4. Session 1: condition and card taken from `counterbalancing.csv`.
5. Post-session questionnaire: Godspeed, manipulation check, task items. Filled in
   at a separate table, away from the robot.
6. Session 2: the other condition and the other card.
7. Post-session questionnaire again.
8. Final questions: preference, noticed difference, comments.
9. Debriefing: explain the manipulation and ask the participant not to tell future
   participants.

## Pilot

Run the full procedure with 1–2 people who are **not** counted. Check the timing,
that every expression appears, that the questionnaire links work, and that the
logs are written. Fix any problems, then freeze the code (git tag `study-v1`) and
don't change it during data collection.

## Analysis plan

- Scale scores = mean of the items. The Perceived Safety items *Calm–Agitated* and
  *Still–Surprised* are reverse-coded (6 − x), so that a higher score always means
  feeling safer/calmer. NARS S3 items (3, 5, 6) are reverse-coded.
- Internal consistency: Cronbach's α per scale.
- Descriptive statistics per condition: mean, SD, median, mode.
- Paired comparison per scale: Wilcoxon signed-rank test (small N, ordinal data),
  matched-pairs rank-biserial correlation as effect size, Holm correction across the
  five Godspeed scales.
- Order/period checks: is the improved − baseline difference the same for both
  condition orders (Mann–Whitney)? Is session 2 rated differently from session 1?
- Manipulation check: same paired test. If participants did not notice the
  expressions, the Godspeed results cannot be attributed to them.
- Logs: per-condition medians of duration, turns, latency, and tag compliance.
- Report all results, including null and negative ones.

Everything above is computed by `analysis/analyze.py`.
