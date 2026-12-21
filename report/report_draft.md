# Robot Barista: Does an LLM-Chosen Facial Expression Change How the Robot Is Perceived?

*Shared report, Advanced Topics in Robotics: HRI assignment. Group: Michael Fantinato, Benedek Szabo.*

## 1. Research question, hypotheses and variables

Most social robots express affect through only some of the modalities available to
them, which leaves room to add new ones (Frederiksen & Støy, 2019). Our robot barista
already uses a local LLM to write its replies, so the LLM "knows" whether a reply is an
apology, a surprise or an order confirmation, and can also choose a face that fits it. Our
research question was whether a robot barista
whose face shows an expression chosen by the LLM for each reply is rated differently
on the Godspeed dimensions than the same robot with a neutral face.

The independent variable was the facial expression, varied within subjects: an
always neutral face (*baseline*) or the expressions chosen by the LLM (*improved*). The
dependent variables
were the five Godspeed scales (Bartneck et al., 2009). We also collected a manipulation
check and two task items (Table 1), the participants' preference and the robot's logs.

We expected the expressive face to raise Anthropomorphism and Animacy (H1) and
Likeability (H2). As an exploratory question, we also checked whether it would raise
Perceived Intelligence (H3). Finally, we expected no difference in Perceived Safety, in
the task items or in the latency (H4), since the face should not affect them.

## 2. Implementation

Both conditions run on the system we were given. MediaPipe tracks the participant's
face, voice activity detection ends a turn after 3 s of silence, Faster-Whisper
(`tiny.en`) transcribes the speech, the local LLM *nvidia-nemotron-3-nano-4b* runs in
LM Studio, and Piper speaks the reply. The system prompt makes the LLM a barista with a
fixed menu, asks it to take the order step by step (drink, size, milk, extras, then
confirmation) and keeps its replies to one or two sentences. Once a face has been visible for 0.8 s, the robot greets the
participant ("Hi! What can I make you today?" or a variant). It speaks each reply
sentence by sentence while the LLM is still generating it.

Our change is in the prompt. The LLM has to start every reply with one of five tags:
`[NEUTRAL]`, `[HAPPY]`, `[APOLOGETIC]` for a mistake or an item that is not on the
menu, `[SURPRISED]` for an unusual request, and `[PLAYFUL]` for the order confirmation.
The tag is removed from the token stream before the text is spoken. In the improved condition, the tag sets an expression on the face's LED grid
(Figure 1) while the robot speaks, and the greeting is shown as HAPPY. The mouth keeps
its talking animation under every expression. In the baseline the tag is still
produced and logged, but the face stays neutral, so the replies and their timing are
the same in both conditions. In a pilot test, with the history stored without tags,
the model stopped tagging after the first turn (19 of 34 replies tagged). With the tags
kept in the history, 34 of 34 had one.

![Figure 1](figures/robot_expressions.png){width=66%}
*Figure 1. The robot face: neutral (used throughout the baseline) and the four
expressions of the improved condition.*

## 3. Experiment

Seven people took part, 4 men and 3 women aged 21 to 33 (M = 25.9, SD = 4.0). They
were friends of ours from different fields, from computer science to psychology and
business. All completed both conversations and none
was excluded. On a 1–5 scale, their median comfort with English was 4, their median use
of AI chatbots 4, of voice assistants 2, and their experience with robots 1. Their mean
NARS score was 2.60 (SD = 0.36). The sessions took place in a closed group study room,
with the robot running on a laptop on a table in front of the participant, as if at a
counter. One facilitator read the instructions from a script and did not interact
during the conversations. A session took 10–12 minutes.

To control for order effects, we
crossed the condition order with two equivalent order cards and assigned them in
rotation: P01, P03, P05 and P07 had the baseline first, and P02, P04 and P06 had the
improved condition first. Card A asked for a medium latte with oat milk and vanilla
syrup, card B for a large cappuccino with whole milk and an extra shot. Both also asked
about an item that is not on the menu, a pumpkin spice latte (A) or a matcha latte (B).
Each session followed the same steps:

1. The participant gave consent. We introduced the robot as "a robot barista: a robot
   face on this laptop screen", without mentioning its expressions.
2. The participant filled in a background form with age, gender, field, comfort with
   English, use of AI chatbots and voice assistants, experience with robots and
   programming (1–5), and the NARS (Nomura et al., 2006).
3. The participant read the first card, turned it face down and ordered in English until
   the robot confirmed an order, even a wrong one, for at most 3 minutes. Then they
   filled in the 24 Godspeed items (1–5, without scale names), the manipulation check
   and the task items.
4. The same followed with the other condition and the other card.
5. A final form asked which conversation they preferred and why, what differences they
   noticed and for comments. In the debriefing they named the conversation with the
   expressive face and said how confident they were.

A few things did not go as planned. P03's first conversation was restarted after 25 s,
because the microphone was not working and nothing was transcribed. We analysed the
restarted one. P04 asked whether the robot could hear well and got the scripted answer.
P07 laughed and looked at the facilitator when the robot said "Yes!" to matcha, but the
facilitator did not react.

For each Godspeed scale we took the mean of its items, after reverse-coding
*Calm–Agitated* and *Still–Surprised*, and used Cronbach's α to check that the items of
each scale agreed. We compared the two conditions with exact Wilcoxon signed-rank
tests, reported the effect size r, and used the Holm correction for the five scales.
With only 7 participants the smallest possible p is .016, so no difference could stay
significant after the correction, and we look mostly at the effect sizes. Mann–Whitney
tests checked whether the order of the conditions mattered, and we describe the logs
without tests.

## 4. Results

The manipulation worked. All seven participants rated *the face changed* and *the face
showed emotions* higher in the improved condition. Four also rated *the expressions
matched the speech* higher, and the other three gave the same score. In the debriefing,
all seven said the two conversations were different and correctly named the one with
the expressive face, with a confidence between 60 and 90 % (Table 1).

*Table 1. Manipulation check and task items (1 = strongly disagree, 5 = strongly agree):
M (SD) per condition, exact Wilcoxon signed-rank tests (not corrected), N = 7.*

| Item | Baseline | Improved | p | r |
|---|---|---|---|---|
| The face changed its expression | 3.00 (0.82) | 4.43 (0.79) | .016 | 1.00 |
| The expressions matched the speech | 2.86 (0.90) | 4.29 (0.76) | .125 | 1.00 |
| The face showed emotions | 2.57 (0.79) | 4.00 (0.82) | .016 | 1.00 |
| It was easy to order my drink | 3.57 (0.98) | 3.71 (0.76) | 1.000 | 0.05 |
| The robot understood what I wanted | 3.29 (0.95) | 3.43 (1.13) | 1.000 | 0.07 |

Cronbach's α was between .79 and .96 for four Godspeed scales, but lower for Perceived
Safety (.58 and .63).
The clearest change was in Anthropomorphism, which was higher with the expressive face
for all seven participants. Animacy was higher for five, the same for one
and lower for one. Neither difference stays significant after the Holm correction (H1,
Table 2, Figure 2). Likeability rose a little, but not significantly (H2),
and Perceived Intelligence did not change (H3).

Perceived Safety went the other way. Four participants rated it lower with the
expressive face and three gave the same score (H4, not significant). Most of this drop
comes from a single item, *Still–Surprised*, whose raw mean went from 1.86 to 2.86,
while the other two items changed by 0.14 or less. The order of the conditions did not
affect any of the differences (Mann–Whitney p = .629–1.00).

*Table 2. Godspeed scores (1–5) per condition: M (SD) and median difference
(improved minus baseline). Exact Wilcoxon signed-rank tests, N = 7. r = matched-pairs rank-biserial
correlation.*

| Scale | Baseline | Improved | Mdn diff | p | p Holm | r |
|---|---|---|---|---|---|---|
| Anthropomorphism | 3.06 (0.54) | 3.69 (0.76) | +0.60 | .016 | .078 | 1.00 |
| Animacy | 2.86 (0.49) | 3.24 (0.46) | +0.50 | .062 | .250 | 0.90 |
| Likeability | 3.14 (0.90) | 3.34 (0.74) | +0.20 | .344 | .688 | 0.52 |
| Perceived Intelligence | 2.69 (0.41) | 2.66 (0.47) | 0.00 | 1.000 | 1.000 | 0.00 |
| Perceived Safety | 3.90 (0.37) | 3.62 (0.45) | −0.33 | .125 | .375 | −1.00 |

![Figure 2](../analysis/results/fig_godspeed_paired_report.png){width=62%}
*Figure 2. Each participant's Godspeed scores in both conditions. Black bars are
medians.*

The task items were almost the same in the two conditions (Table 1). Of the 14
confirmed orders, 8 matched the card, four in each condition. Four had the wrong drink
(two per condition), one had the wrong milk or extra, and in one the robot took the
question about matcha as an order. Whisper often misheard the drink names, for example
"matcha" as "match a lot". The conversations were short (median 44 s in the
baseline, 43 s in the improved condition). After the participant stopped speaking,
the robot needed a median of 6.9 s (baseline) and 6.8 s (improved) before answering,
including the 3 s silence timeout (range 6.2–7.9 s, H4). The LLM tagged every reply in
both conditions without errors, with a similar mix of expressions: APOLOGETIC 16,
PLAYFUL 12, HAPPY 4, NEUTRAL 3 and SURPRISED 2.

Five participants preferred the expressive conversation and two the baseline.
In the open answers and the debriefing, five said the face made the robot "a bit" more
alive or warmer, while three (P02, P03, P06) said it was "not more competent" or "not
smarter". P01, P04 and P06 said the mistakes and the waiting mattered more than the
face, and noticed the robot winking or looking happy while it confirmed their wrong
order. Three thought the sorry face on "we don't have that" fitted best,
and three found the tongue-out wink odd. P05 found the blushing manipulative, and P02
and P03 said the neutral talking mouth looks like a smile. In both conditions,
participants complained about long waits (6), misunderstandings or wrong
orders (6) and having no way to correct the robot (2).

## References

- Bartneck, C., Kulić, D., Croft, E., & Zoghbi, S. (2009). Measurement instruments for
  the anthropomorphism, animacy, likeability, perceived intelligence, and perceived
  safety of robots. *International Journal of Social Robotics, 1*(1), 71–81.
  https://doi.org/10.1007/s12369-008-0001-3
- Frederiksen, M. R., & Støy, K. (2019). A systematic comparison of affective robot
  expression modalities. In *Proceedings of the IEEE/RSJ International Conference on
  Intelligent Robots and Systems (IROS 2019)* (pp. 1385–1392). IEEE.
- Nomura, T., Suzuki, T., Kanda, T., & Kato, K. (2006). Measurement of negative
  attitudes toward robots. *Interaction Studies, 7*(3), 437–454.
