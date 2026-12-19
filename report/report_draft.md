# Robot Barista: Does an LLM-Chosen Facial Expression Change How the Robot Is Perceived?

*Shared report, Advanced Topics in Robotics: HRI assignment. Group: Michael Fantinato, Benedek Szabo.*

## 1. Research question, hypotheses and variables

Many social robots convey affect mainly through facial expressions, and a few facial
features are enough to do so (Frederiksen & Støy, 2019). Our robot barista generates its replies with a local LLM,
which already "knows" the tone of each reply.

**RQ:** Is a robot barista whose face shows an expression chosen by the LLM to match
each spoken reply rated differently on the Godspeed dimensions than the same robot
with a neutral face?

- **Independent variable:** facial expression, within subjects: *baseline* (always
  neutral) vs *improved* (LLM-chosen expression while each reply is spoken).
- **Dependent variables:** the five Godspeed scales (Bartneck et al., 2009).
- **Other measures:** manipulation check (the face changed, matched the speech, showed
  emotions), task items (easy to order, robot understood), preference, logs.
- **Hypotheses** (improved vs baseline). H1: higher Anthropomorphism and Animacy.
  H2: higher Likeability. H3 (exploratory): higher Perceived Intelligence. H4: no
  difference in Perceived Safety, the task items or latency, which the face should not
  affect.

## 2. Implementation

**Shared platform.** Both conditions use the provided system: MediaPipe face tracking,
voice activity detection with a 3 s silence timeout, Faster-Whisper `tiny.en`, the
local LLM *nvidia-nemotron-3-nano-4b* in LM Studio, and Piper TTS. A system prompt
makes it a barista: a persona ("Marble"), a fixed menu (seven drinks incl. latte and
cappuccino, three sizes, five milks, four extras incl. vanilla and caramel syrup), the order
steps (drink, size, milk, extras, then confirm) and replies of 1–2 sentences. Both
conditions also share a canned greeting ("Hi! What can I make you today?" or a variant)
once a face has been visible for 0.8 s, and replies spoken sentence by sentence while
the LLM generates. A camera hint about the customer's expression, which we had added
earlier, was turned off in both.

**Manipulation.** The prompt makes the LLM start every reply with one tag: `[NEUTRAL]`,
`[HAPPY]` (upbeat), `[APOLOGETIC]` (mistake or item not on the menu), `[SURPRISED]`
(unusual order) or `[PLAYFUL]` (the order confirmation). The tag is parsed from the
token stream and removed before speech. In the **improved** condition it sets an
expression overlay on the face's LED grid (Figure 1), shown while the robot speaks, and
the greeting is shown as HAPPY; the mouth keeps its talking animation. In the
**baseline** the same tag is produced and logged but the face stays neutral, so the
prompt, the reply generation and the timing are the same in both conditions. Replies are kept in the history
with their tag, otherwise the model stopped tagging after the first turn (19 of 34
replies tagged in a scripted test, 34 of 34 with tagged history).

![Figure 1](figures/robot_expressions.png){width=72%}
*Figure 1. The robot face: neutral (the whole baseline) and the four expressions of the
improved condition.*

## 3. Method

**Participants and setting.** Seven people took part (4 men, 3 women; age 21–33, M = 25.9, SD = 4.0), recruited
among our group of friends, from different fields (engineering, computer science,
psychology, biology, architecture, business, economics). All gave written informed
consent, all completed both conversations and none was excluded. Medians (1–5):
comfort with English 4, AI-chatbot use 4, voice-assistant use 2, experience with
robots 1; NARS total M = 2.60, SD = 0.36. Sessions ran on 8–11 December 2026 in a closed group
study room, with the robot on a laptop (built-in webcam and microphone) on a table in
front of the participant as at a counter. One facilitator read the instructions from a script and did
not intervene during the conversations. A session took 10–12 minutes.

**Deviations.** P03's first conversation was restarted after 25 s (wrong microphone
selected, nothing transcribed); the restarted one was analysed. P04 asked if the robot
could hear well and got the scripted answer. P07 laughed and looked at the facilitator
when the robot said "Yes!" to matcha; the facilitator did not react.

**Design.** Within subjects. To control for order effects (Hoffman & Zhao, 2020), the
condition order was crossed with two equivalent order cards and assigned in rotation:
P01, P03, P05 and P07 had the baseline first, P02, P04 and P06 the improved condition.

**Task.** Each card asked for a drink with a size, a milk and an extra (A: medium
latte, oat milk, vanilla syrup; B: large cappuccino, whole milk, extra shot) and for a
question about an item not on the menu (A: pumpkin spice latte; B: matcha latte).

**Procedure.**

1. Consent; the robot was introduced as "a robot barista: a robot face on this laptop
   screen", without mentioning its expressions.
2. Background form: age, gender, field, comfort with English, use of AI chatbots and
   voice assistants, experience with robots and programming (1–5), NARS (Nomura et al., 2006).
3. Conversation 1: card read and turned face down, then ordering in English until the
   robot confirmed an order, even a wrong one (at most 3 minutes). Then the post-session
   form: 24 Godspeed items (1–5, scale names hidden), manipulation check, task items.
4. Conversation 2 with the other condition and card, and the same form.
5. Final form (preferred conversation and why, noticed differences, comments) and
   debriefing: which conversation had the expressive face, and confidence.

**Analysis.** Scale scores are item means (*Calm–Agitated* and *Still–Surprised*
reverse-coded). We report Cronbach's α, M, SD and the mode of the Likert ratings, and exact Wilcoxon signed-rank
tests with the matched-pairs rank-biserial r, Holm-corrected across the five Godspeed
scales. With N = 7 the smallest possible two-sided p is .016, so no scale can reach
p < .05 after correction; we report both p values and effect sizes. Order effects:
Mann–Whitney tests on the difference scores. Logs: duration, turns, latency, tags, and
the recognised speech and confirmed orders compared with the cards.

## 4. Results

**Manipulation check** (Table 1). *The face changed* and *showed emotions* were rated
higher in the improved condition for all 7, *matched the speech* for 4 (3 equal). All 7
noticed a difference and named the expressive conversation correctly (confidence 60–90 %).

*Table 1. Manipulation check and task items (1 = strongly disagree, 5 = strongly agree):
M (SD) and mode per condition, exact Wilcoxon signed-rank tests (not corrected), N = 7.*

| Item | Baseline | Improved | Mode B / I | p | r |
|---|---|---|---|---|---|
| The face changed its expression | 3.00 (0.82) | 4.43 (0.79) | 3 / 5 | .016 | 1.00 |
| The expressions matched the speech | 2.86 (0.90) | 4.29 (0.76) | 2 / 4, 5 | .125 | 1.00 |
| The face showed emotions | 2.57 (0.79) | 4.00 (0.82) | 2 / 4 | .016 | 1.00 |
| It was easy to order my drink | 3.57 (0.98) | 3.71 (0.76) | 4 / 3, 4 | 1.000 | 0.05 |
| The robot understood what I wanted | 3.29 (0.95) | 3.43 (1.13) | 4 / 4 | 1.000 | 0.07 |

**Godspeed** (Table 2, Figure 2). Cronbach's α was .79–.96 except for Perceived Safety
(.58 baseline, .63 improved). Anthropomorphism was higher in the improved condition for
all seven participants and Animacy for five (one equal, one lower), but neither is
significant after Holm correction (H1). Likeability was higher on average, not
significantly (H2), and Perceived Intelligence did not differ (H3). Perceived Safety was
lower in the improved condition for 4 participants and equal for 3, not significantly
(H4). Of its items, *Still–Surprised* changed most (raw means 1.86 vs 2.86), while
*Anxious–Relaxed* (3.57 vs 3.71) and *Calm–Agitated* (2.00 vs 2.00) were almost
unchanged. The improved − baseline differences did not depend on the
condition order (Mann–Whitney p = .629–1.00), and session 2 was not rated differently
from session 1 (p = .594–1.00).

*Table 2. Godspeed scores (1–5) per condition: M (SD), mode of the item ratings
(B = baseline, I = improved) and median improved − baseline difference. Exact Wilcoxon
signed-rank tests, N = 7; r = matched-pairs rank-biserial correlation.*

| Scale | Baseline | Improved | Mode B / I | Mdn diff | p | p Holm | r |
|---|---|---|---|---|---|---|---|
| Anthropomorphism | 3.06 (0.54) | 3.69 (0.76) | 3 / 4 | +0.60 | .016 | .078 | 1.00 |
| Animacy | 2.86 (0.49) | 3.24 (0.46) | 3 / 3 | +0.50 | .062 | .250 | 0.90 |
| Likeability | 3.14 (0.90) | 3.34 (0.74) | 3 / 3 | +0.20 | .344 | .688 | 0.52 |
| Perceived Intelligence | 2.69 (0.41) | 2.66 (0.47) | 3 / 3 | 0.00 | 1.000 | 1.000 | 0.00 |
| Perceived Safety | 3.90 (0.37) | 3.62 (0.45) | 4 / 3 | −0.33 | .125 | .375 | −1.00 |

![Figure 2](../analysis/results/fig_godspeed_paired_report.png){width=86%}
*Figure 2. Each participant's Godspeed scores in both conditions. Black bars are
medians.*

**Task and logs.** The task items did not differ (Table 1). 8 of 14 confirmations
matched the card (4 per condition); 4 named the wrong drink (2 per condition), 1 had
the wrong milk or extra, and in 1 the question about matcha was confirmed as an order.
Whisper recognised "matcha" in 3 of 10 mentions (otherwise e.g. "match a lot"),
"cappuccino" in 4 of 9 and "latte" in 11 of 24. Median duration was 44 s (baseline) vs
43 s (improved), range 31–95 s, with a median of 2 user turns (2–5). Median latency
from the end of speech to the first spoken sentence, including the 3 s silence timeout,
was 6.9 vs 6.8 s (6.2–7.9 s), so latency did not differ either (H4). Every
reply carried a tag in both conditions (APOLOGETIC 16, PLAYFUL 12, HAPPY 4, NEUTRAL 3,
SURPRISED 2), with a similar mix across conditions and no LLM errors.

**Preference.** 5 participants preferred the improved conversation and 2 the baseline
(binomial p = .453). Four (P01, P03, P06, P07) had one correct and one wrong
confirmation: 3 of them preferred the correct session (2 improved, 1 baseline), and
for 3 the correct session had the higher Perceived Intelligence (median difference
+0.4; not tested, n = 4).

**Open answers and debriefing comments** (number of participants):

- The face made the robot "a bit" more alive or warmer (5), "not more competent" or
  "not smarter" (3: P02, P03, P06).
- The mistakes and the waiting mattered more than the face, and the robot winked or
  looked happy while confirming their wrong order (3: P01, P04, P06).
- Fitted best: the sorry face on "we don't have that" (3); odd: the tongue-out wink (3).
- The blushing felt manipulative (P05). The neutral talking mouth looks like a smile
  (P02, P03).
- Both conditions: long waits (6), misunderstandings or wrong orders (6), no way to correct (2).

## References

- Bartneck, C., Kulić, D., Croft, E., & Zoghbi, S. (2009). Measurement instruments for
  the anthropomorphism, animacy, likeability, perceived intelligence, and perceived
  safety of robots. *International Journal of Social Robotics, 1*(1), 71–81.
  https://doi.org/10.1007/s12369-008-0001-3
- Frederiksen, M. R., & Støy, K. (2019). A systematic comparison of affective robot
  expression modalities. In *Proceedings of the IEEE/RSJ International Conference on
  Intelligent Robots and Systems (IROS 2019)* (pp. 1385–1392). IEEE.
- Hoffman, G., & Zhao, X. (2020). A primer for conducting experiments in human–robot
  interaction. *ACM Transactions on Human-Robot Interaction, 10*(1), Article 6.
  https://doi.org/10.1145/3412374
- Nomura, T., Suzuki, T., Kanda, T., & Kato, K. (2006). Measurement of negative
  attitudes toward robots. *Interaction Studies, 7*(3), 437–454.
