# Results — SIMULATED PARTICIPANTS (LLM agents, not people)

Participants with both sessions: **N = 12**
Order: baseline first: 6, improved first: 6

## Participants

Age: M = 32.7, SD = 14.7, range 20–63.  Gender: woman 6, man 5, non-binary 1.

| Item (1–5) | Median | M | SD |
|---|---|---|---|
| Comfort with English | 4.0 | 4.00 | 1.04 |
| AI chatbot use | 4.0 | 3.42 | 1.56 |
| Voice assistant use | 2.0 | 2.42 | 1.24 |
| Experience with robots | 1.0 | 1.75 | 1.22 |
| Programming experience | 1.5 | 2.42 | 1.68 |

| NARS subscale (1–5, higher = more negative) | M | SD | Median | α |
|---|---|---|---|---|
| S1 (interaction situations) | 2.01 | 0.66 | 1.75 | 0.92 |
| S2 (social influence) | 2.98 | 0.52 | 2.90 | 0.83 |
| S3 (emotions in interaction) | 3.17 | 0.81 | 3.33 | 0.80 |
| Total | 2.61 | 0.57 | 2.39 | 0.93 |

## Godspeed

Scale score = mean of items (1–5). Perceived Safety items *Calm–Agitated* and *Still–Surprised* reverse-coded. Wilcoxon signed-rank test (improved vs baseline), effect size = matched-pairs rank-biserial r (positive = higher in improved), p Holm-corrected across the five scales.

### Descriptives

| Scale | Condition | M | SD | Median | Mode (items) | α |
|---|---|---|---|---|---|---|
| Anthropomorphism | Baseline | 2.35 | 0.24 | 2.40 | 2 | 0.65 |
| Anthropomorphism | Improved | 2.93 | 0.41 | 3.00 | 3 | 0.86 |
| Animacy | Baseline | 2.83 | 0.28 | 3.00 | 2/3 | 0.75 |
| Animacy | Improved | 3.47 | 0.32 | 3.50 | 4 | 0.84 |
| Likeability | Baseline | 3.85 | 0.35 | 4.00 | 4 | 0.97 |
| Likeability | Improved | 4.18 | 0.56 | 4.20 | 4 | 0.95 |
| Perceived Intelligence | Baseline | 3.38 | 0.55 | 3.50 | 3 | 0.92 |
| Perceived Intelligence | Improved | 3.45 | 0.44 | 3.50 | 4 | 0.87 |
| Perceived Safety | Baseline | 3.94 | 0.24 | 4.00 | 4 | 0.57 |
| Perceived Safety | Improved | 3.61 | 0.24 | 3.67 | 4 | 0.57 |

### Paired tests

| Scale | Median diff | W | n≠0 | p | r_rb | p (Holm) |
|---|---|---|---|---|---|---|
| Anthropomorphism | 0.50 | 0.0 | 11 | < .001 | 1.00 | 0.004 |
| Animacy | 0.50 | 0.0 | 12 | < .001 | 1.00 | 0.002 |
| Likeability | 0.20 | 0.0 | 10 | 0.002 | 1.00 | 0.004 |
| Perceived Intelligence | 0.00 | 17.0 | 8 | 0.961 | -0.06 | 0.961 |
| Perceived Safety | -0.33 | 1.5 | 12 | 0.001 | -0.96 | 0.004 |

### Order and period checks

If the improved − baseline difference depends on which came first, or if session 2 is rated differently regardless of condition, part of the effect may be order/novelty rather than the faces.

| Scale | Median diff, baseline first | Median diff, improved first | Order effect p (Mann–Whitney) | Session 2 vs 1 p | Session 2 vs 1 r_rb |
|---|---|---|---|---|---|
| Anthropomorphism | 0.60 | 0.40 | 0.250 | 0.526 | 0.23 |
| Animacy | 0.50 | 0.50 | 0.720 | 0.884 | -0.06 |
| Likeability | 0.20 | 0.20 | 0.209 | 0.547 | -0.25 |
| Perceived Intelligence | -0.20 | 0.00 | 0.189 | 0.312 | -0.44 |
| Perceived Safety | -0.33 | -0.33 | 0.070 | 0.431 | -0.29 |

## Manipulation check and task items

| Item (1–5 agree) | Baseline M (SD) | Improved M (SD) | Mode B / I | p | r_rb |
|---|---|---|---|---|---|
| MC: face changed | 2.42 (0.51) | 4.75 (0.45) | 2 / 5 | < .001 | 1.00 |
| MC: face matched speech | 3.00 (0.00) | 3.67 (0.49) | 3 / 4 | 0.008 | 1.00 |
| MC: face showed emotions | 2.08 (0.29) | 4.25 (0.45) | 2 / 4 | < .001 | 1.00 |
| Task: easy to order | 4.42 (0.90) | 4.75 (0.45) | 5 / 5 | 0.531 | 0.43 |
| Task: robot understood | 4.17 (1.19) | 4.58 (0.51) | 5 / 5 | 0.500 | 0.47 |

## Preference

Preferred improved: 9, baseline: 2, no preference: 1 (binomial test vs 50/50 among those with a preference: p = 0.065).  
Noticed a difference between the conversations: 12 of 12.

Open answers are in `open_answers.csv` (use them for the discussion, and quote them anonymously).

## Interaction logs

One session per participant × condition (the last one with a conversation). Latency = from the end of the participant's speech to the robot's first sentence being queued for speech (includes the 3 s silence timeout). The tag mix should be similar in both conditions: the LLM tags in both, only the improved face shows it.

| Condition | Sessions | Duration s, median | User turns, median | Response latency s, median | Replies with tag | Tag mix | LLM errors |
|---|---|---|---|---|---|---|---|
| Baseline | 12 | 41.1 | 2.0 | 6.40 | 100% | APOLOGETIC 11, PLAYFUL 11, SURPRISED 1, HAPPY 1 | 0 |
| Improved | 12 | 47.1 | 2.0 | 6.60 | 100% | PLAYFUL 12, APOLOGETIC 8, SURPRISED 3, HAPPY 2, NEUTRAL 1 | 0 |

## Figures

- `fig_godspeed_paired.png`: each participant's two scores per scale
- `fig_godspeed_differences.png`: improved − baseline per participant
- `fig_checks_paired.png`: manipulation check and task items
