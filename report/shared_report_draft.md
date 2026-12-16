# Robot Barista: Does an LLM-Chosen Facial Expression Change How the Robot Is Perceived?

*Shared report — Advanced Topics in Robotics, HRI assignment. Group: [name 1], [name 2].*

> **Draft.** Text in [brackets] must be filled in or checked after the study.
> Numbers come from `analysis/results/summary.md`. Target length: 2–3 pages, figures
> included. As the course requires, this part presents methods and results
> objectively; interpretation goes in each member's individual report.

## 1. Research question, hypotheses and variables

Facial expressions are one of the most widely used ways for social robots to
convey affect (Frederiksen & Stoy, 2019). Our screen-based barista robot generates
its replies with a local LLM, which already "knows" the tone of each reply. We ask:

**RQ:** Does a robot barista whose face shows an expression matching the tone of
each spoken reply, chosen by the LLM, get rated differently on the Godspeed
dimensions than the same robot with a neutral face?

- **Independent variable:** facial expression, two levels: *baseline* (always
  neutral) and *improved* (LLM-chosen expression shown while each reply is spoken).
- **Dependent variables:** Godspeed scores (Bartneck et al., 2009): Anthropomorphism,
  Animacy, Likeability, Perceived Intelligence, Perceived Safety.
- **Manipulation check:** three Likert items on whether the face changed, matched
  the speech, and showed emotions.
- **Secondary measures:** two task items (ease of ordering, feeling understood),
  interaction logs (duration, turns, response latency), preference.
- **Hypotheses:**
  - H1: Anthropomorphism and Animacy are higher in the improved condition.
  - H2: Likeability is higher in the improved condition.
  - H3 (exploratory): Perceived Intelligence is higher in the improved condition.
  - No difference is expected for Perceived Safety, the task items, or latency.

## 2. Implementation

**Platform (both conditions).** The provided system: MediaPipe face tracking,
volume-based voice activity detection with a 3 s silence timeout, Faster-Whisper
`tiny.en` speech recognition, the local LLM *nvidia-nemotron-3-nano-4b* in LM Studio,
and Piper TTS. We made it a barista with a system prompt that defines a persona
("Marble"), a fixed menu, the order-taking procedure (ask for drink, size, milk and
extras, then confirm), and short spoken replies with no emoji. This prompt-only
version is saved as the git tag `baseline-barista`. Both conditions also share
three changes made to the platform:

- a canned greeting spoken once a face has been visible for 0.8 s;
- replies are spoken sentence by sentence while the LLM is still generating;
- `max_tokens` is reduced to 150.

These were kept identical in both conditions, so that the face is the only
difference between them.

**The manipulation.** The prompt tells the LLM to start every reply with one tag:
`[NEUTRAL]`, `[HAPPY]`, `[APOLOGETIC]`, `[SURPRISED]`, or `[PLAYFUL]`. PLAYFUL is
reserved for the order confirmation. The tag is parsed from the token stream and
removed before speech. In the **improved** condition it immediately sets an
expression overlay, drawn as lit/unlit cells on the face's own LED grid
(Figure 1). The overlay stays for the whole reply and goes back to neutral when the
robot stops speaking; the mouth keeps its talking animation. In the **baseline**,
the identical tag is produced and logged but the face stays neutral. The prompt,
replies and timing are therefore the same in both conditions. A pilot with 34
scripted replies showed that the model stopped tagging after the first turn when
its history held untagged replies (19/34 tagged). We store tagged replies in the
history, which gave 34/34. The code runs either condition with
`--condition baseline|improved` and writes a per-session event log.

![Figure 1](figures/robot_expressions.png)
*Figure 1. The robot face: neutral (shown throughout in the baseline) and the four
expressions shown in the improved condition.*

## 3. Method

**Design.** Within-subjects. Each participant ordered once in each condition. The
condition order was crossed with the order of two equivalent order cards and
assigned in rotation, giving four counterbalancing cells.

**Participants.** [N] participants ([recruitment, e.g. students at ...]), aged
[M = ..., SD = ..., range ...], [gender split]. [Familiarity with AI chatbots,
voice assistants and robots: medians ...]. NARS total [M = ..., SD = ...].
[k participants excluded because ...].

**Setting.** [Room], [date range]. Laptop ([model]) with its built-in camera,
microphone and speakers. Participant seated about 70 cm from the screen, in front
lighting. Two experimenters with fixed roles: the facilitator followed a written
script, and the operator ran the laptop out of view.

**Procedure.**
1. Informed consent.
2. Background questions and NARS (Nomura et al., 2006).
3. Standard instructions. The robot was introduced only as "a robot barista"; the
   face was never mentioned.
4. Session 1: the participant memorised an order card and ordered until the robot
   confirmed (maximum 3 minutes).
5. Godspeed, the manipulation check, and the task items.
6. Session 2 with the other condition and card, followed by the same
   questionnaire.
7. Preference and open questions.
8. Debriefing.

Each card asked for one drink with a size, a milk and an extra, plus one item that
is not on the menu (pumpkin spice / matcha latte). Sessions took [~20–25] minutes.
[Report deviations: restarts, freezes, noise, ...]

**Analysis.** Scale score = mean of the items. The Godspeed safety items
*Calm–Agitated* and *Still–Surprised* were reverse-coded. We report Cronbach's α,
descriptive statistics per condition, and Wilcoxon signed-rank tests with the
matched-pairs rank-biserial r. p-values are Holm-corrected across the five Godspeed
scales. Order effects were checked with Mann–Whitney tests on the difference
scores.

## 4. Results

**Manipulation check.** [Improved vs baseline on "the face showed emotions":
M = ... vs ..., p ..., r = ...]. [k of N] participants reported noticing a
difference between the conversations.

**Godspeed.** Table 1 and Figure 2. [Internal consistency: α from ... to ...; note
any scale below .7.]

*Table 1. Godspeed scores (1–5) per condition, with paired Wilcoxon tests.*

| Scale | Baseline M (SD) | Improved M (SD) | Median diff | p (Holm) | r_rb |
|---|---|---|---|---|---|
| Anthropomorphism | | | | | |
| Animacy | | | | | |
| Likeability | | | | | |
| Perceived Intelligence | | | | | |
| Perceived Safety | | | | | |

![Figure 2](../analysis/results/fig_godspeed_paired.png)
*Figure 2. Each participant's Godspeed scores in both conditions. Black bars are
medians.*

**Order effects.** [Difference scores for baseline-first vs improved-first: ...
Session 2 vs session 1: ...]

**Task and logs.** [Ease of ordering, feeling understood: ... Duration median ...
vs ... s; user turns ...; response latency ... vs ... s; replies with a tag ...%;
tag mix in each condition ...; LLM errors ...].

**Preference.** [k] preferred the improved conversation, [k] the baseline, and [k]
had no preference (binomial p = ...).

## References

- Bartneck, C., Kulić, D., Croft, E., & Zoghbi, S. (2009). Measurement instruments
  for the anthropomorphism, animacy, likeability, perceived intelligence, and
  perceived safety of robots. *International Journal of Social Robotics, 1*(1),
  71–81. https://doi.org/10.1007/s12369-008-0001-3
- Bartneck, C., Belpaeme, T., Eyssel, F., Kanda, T., Keijsers, M., & Šabanović, S.
  (2020). *Human-Robot Interaction: An Introduction*. Cambridge University Press.
- Frederiksen, M. R., & Stoy, K. (2019). A systematic comparison of affective robot
  expression modalities. IEEE. [check the exact venue on the preprint]
- Hoffman, G., & Zhao, X. (2020). A primer for conducting experiments in
  human–robot interaction. *ACM Transactions on Human-Robot Interaction, 10*(1),
  Article 6. https://doi.org/10.1145/3412374
- Nomura, T., Suzuki, T., Kanda, T., & Kato, K. (2006). Measurement of negative
  attitudes toward robots. *Interaction Studies, 7*(3), 437–454.
- Skantze, G. (2021). Turn-taking in conversational systems and human-robot
  interaction: A review. *Computer Speech & Language, 67*, 101178.
