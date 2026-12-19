# Results — SIMULATED PARTICIPANTS, sessions with a wrong confirmation excluded (P02, P08, P11)

Participants with both sessions: **N = 9** (excluded: P02, P08, P11)
Order: baseline first: 5, improved first: 4

## Participants

Age: M = 32.4, SD = 16.2, range 20–63.  Gender: man 4, woman 4, non-binary 1.

| Item (1–5) | Median | M | SD |
|---|---|---|---|
| Comfort with English | 4.0 | 4.00 | 1.12 |
| AI chatbot use | 4.0 | 3.33 | 1.66 |
| Voice assistant use | 2.0 | 2.11 | 1.05 |
| Experience with robots | 2.0 | 2.00 | 1.32 |
| Programming experience | 2.0 | 2.56 | 1.74 |

| NARS subscale (1–5, higher = more negative) | M | SD | Median | α |
|---|---|---|---|---|
| S1 (interaction situations) | 2.09 | 0.75 | 1.67 | 0.92 |
| S2 (social influence) | 2.98 | 0.60 | 2.80 | 0.90 |
| S3 (emotions in interaction) | 3.37 | 0.77 | 3.33 | 0.76 |
| Total | 2.68 | 0.65 | 2.36 | 0.95 |

## Godspeed

Scale score = mean of items (1–5). Perceived Safety items *Calm–Agitated* and *Still–Surprised* reverse-coded. Wilcoxon signed-rank test (improved vs baseline), effect size = matched-pairs rank-biserial r (positive = higher in improved), p Holm-corrected across the five scales.

### Descriptives

| Scale | Condition | M | SD | Median | Mode (items) | α |
|---|---|---|---|---|---|---|
| Anthropomorphism | Baseline | 2.33 | 0.26 | 2.40 | 2 | 0.69 |
| Anthropomorphism | Improved | 2.82 | 0.39 | 3.00 | 3 | 0.85 |
| Animacy | Baseline | 2.83 | 0.29 | 3.00 | 2/3 | 0.83 |
| Animacy | Improved | 3.39 | 0.31 | 3.50 | 4 | 0.85 |
| Likeability | Baseline | 3.80 | 0.40 | 4.00 | 4 | 0.97 |
| Likeability | Improved | 4.02 | 0.51 | 4.20 | 4 | 0.96 |
| Perceived Intelligence | Baseline | 3.60 | 0.32 | 3.60 | 4 | 0.79 |
| Perceived Intelligence | Improved | 3.33 | 0.44 | 3.40 | 3 | 0.87 |
| Perceived Safety | Baseline | 4.00 | 0.17 | 4.00 | 4 | 0.17 |
| Perceived Safety | Improved | 3.59 | 0.28 | 3.67 | 4 | 0.60 |

### Paired tests

| Scale | Median diff | W | n≠0 | p | r_rb | p (Holm) |
|---|---|---|---|---|---|---|
| Anthropomorphism | 0.40 | 0.0 | 8 | 0.008 | 1.00 | 0.023 |
| Animacy | 0.50 | 0.0 | 9 | 0.004 | 1.00 | 0.020 |
| Likeability | 0.20 | 0.0 | 7 | 0.016 | 1.00 | 0.031 |
| Perceived Intelligence | -0.20 | 0.0 | 5 | 0.062 | -1.00 | 0.062 |
| Perceived Safety | -0.33 | 0.0 | 9 | 0.004 | -1.00 | 0.020 |

### Order and period checks

If the improved − baseline difference depends on which came first, or if session 2 is rated differently regardless of condition, part of the effect may be order/novelty rather than the faces.

| Scale | Median diff, baseline first | Median diff, improved first | Order effect p (Mann–Whitney) | Session 2 vs 1 p | Session 2 vs 1 r_rb |
|---|---|---|---|---|---|
| Anthropomorphism | 0.60 | 0.40 | 0.041 | 0.172 | 0.58 |
| Animacy | 0.50 | 0.50 | 0.662 | 0.680 | 0.20 |
| Likeability | 0.20 | 0.20 | 0.661 | 1.000 | 0.00 |
| Perceived Intelligence | -0.20 | 0.00 | 0.297 | 0.500 | -0.47 |
| Perceived Safety | -0.33 | -0.33 | 0.143 | 0.438 | -0.36 |

## Manipulation check and task items

| Item (1–5 agree) | Baseline M (SD) | Improved M (SD) | Mode B / I | p | r_rb |
|---|---|---|---|---|---|
| MC: face changed | 2.44 (0.53) | 4.78 (0.44) | 2 / 5 | 0.004 | 1.00 |
| MC: face matched speech | 3.00 (0.00) | 3.67 (0.50) | 3 / 4 | 0.031 | 1.00 |
| MC: face showed emotions | 2.11 (0.33) | 4.11 (0.33) | 2 / 4 | 0.004 | 1.00 |
| Task: easy to order | 4.78 (0.44) | 4.67 (0.50) | 5 / 5 | 1.000 | -0.33 |
| Task: robot understood | 4.67 (0.50) | 4.44 (0.53) | 5 / 4 | 0.500 | -1.00 |

## Preference

Preferred improved: 6, baseline: 2, no preference: 1 (binomial test vs 50/50 among those with a preference: p = 0.289).  
Noticed a difference between the conversations: 9 of 9.

Open answers are in `open_answers.csv` (use them for the discussion, and quote them anonymously).

## Interaction logs

One session per participant × condition (the last one with a conversation). Latency = from the end of the participant's speech to the robot's first sentence being queued for speech (includes the 3 s silence timeout). The tag mix should be similar in both conditions: the LLM tags in both, only the improved face shows it.

| Condition | Sessions | Duration s, median | User turns, median | Response latency s, median | Replies with tag | Tag mix | LLM errors |
|---|---|---|---|---|---|---|---|
| Baseline | 9 | 41.5 | 2.0 | 6.31 | 100% | APOLOGETIC 9, PLAYFUL 8, SURPRISED 1, HAPPY 1 | 0 |
| Improved | 9 | 44.9 | 2.0 | 6.61 | 100% | PLAYFUL 9, APOLOGETIC 5, SURPRISED 3, HAPPY 2, NEUTRAL 1 | 0 |

## Figures

- `fig_godspeed_paired.png`: each participant's two scores per scale
- `fig_godspeed_differences.png`: improved − baseline per participant
- `fig_checks_paired.png`: manipulation check and task items
