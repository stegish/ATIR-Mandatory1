# Results — SIMULATED PARTICIPANTS (LLM agents, not people)

Participants with both sessions: **N = 16**
Order: baseline first: 8, improved first: 8

## Participants

Age: M = 31.8, SD = 13.4, range 19–63.  Gender: woman 8, man 7, non-binary 1.

| Item (1–5) | Median | M | SD |
|---|---|---|---|
| Comfort with English | 4.0 | 3.94 | 1.06 |
| AI chatbot use | 4.0 | 3.50 | 1.51 |
| Voice assistant use | 2.0 | 2.50 | 1.32 |
| Experience with robots | 1.0 | 1.69 | 1.14 |
| Programming experience | 1.5 | 2.31 | 1.62 |

| NARS subscale (1–5, higher = more negative) | M | SD | Median | α |
|---|---|---|---|---|
| S1 (interaction situations) | 2.04 | 0.67 | 1.92 | 0.88 |
| S2 (social influence) | 2.90 | 0.58 | 2.90 | 0.89 |
| S3 (emotions in interaction) | 3.02 | 0.80 | 3.00 | 0.87 |
| Total | 2.56 | 0.62 | 2.46 | 0.95 |

## Godspeed

Scale score = mean of items (1–5). Perceived Safety items *Calm–Agitated* and *Still–Surprised* reverse-coded. Wilcoxon signed-rank test (improved vs baseline), effect size = matched-pairs rank-biserial r (positive = higher in improved), p Holm-corrected across the five scales.

### Descriptives

| Scale | Condition | M | SD | Median | Mode (items) | α |
|---|---|---|---|---|---|---|
| Anthropomorphism | Baseline | 2.53 | 0.52 | 2.60 | 3 | 0.88 |
| Anthropomorphism | Improved | 2.86 | 0.61 | 3.00 | 3 | 0.90 |
| Animacy | Baseline | 2.92 | 0.38 | 3.00 | 3 | 0.78 |
| Animacy | Improved | 3.31 | 0.48 | 3.25 | 4 | 0.87 |
| Likeability | Baseline | 3.64 | 0.60 | 3.80 | 4 | 0.92 |
| Likeability | Improved | 3.84 | 0.75 | 3.50 | 3 | 0.94 |
| Perceived Intelligence | Baseline | 2.98 | 0.79 | 3.00 | 3 | 0.94 |
| Perceived Intelligence | Improved | 3.00 | 0.74 | 3.10 | 3 | 0.95 |
| Perceived Safety | Baseline | 3.94 | 0.30 | 4.00 | 4 | 0.54 |
| Perceived Safety | Improved | 3.71 | 0.34 | 3.67 | 4 | 0.48 |

### Paired tests

| Scale | Median diff | W | n≠0 | p | r_rb | p (Holm) |
|---|---|---|---|---|---|---|
| Anthropomorphism | 0.40 | 9.0 | 14 | 0.006 | 0.83 | 0.018 |
| Animacy | 0.33 | 13.0 | 16 | 0.004 | 0.81 | 0.016 |
| Likeability | 0.30 | 27.0 | 14 | 0.107 | 0.49 | 0.213 |
| Perceived Intelligence | -0.20 | 57.5 | 15 | 0.887 | -0.04 | 0.887 |
| Perceived Safety | -0.33 | 0.0 | 11 | < .001 | -1.00 | 0.005 |

### Order and period checks

If the improved − baseline difference depends on which came first, or if session 2 is rated differently regardless of condition, part of the effect may be order/novelty rather than the faces.

| Scale | Median diff, baseline first | Median diff, improved first | Order effect p (Mann–Whitney) | Session 2 vs 1 p | Session 2 vs 1 r_rb |
|---|---|---|---|---|---|
| Anthropomorphism | 0.40 | 0.10 | 0.136 | 0.242 | 0.35 |
| Animacy | 0.50 | 0.33 | 0.303 | 0.345 | 0.26 |
| Likeability | 0.20 | 0.30 | 0.491 | 0.467 | 0.22 |
| Perceived Intelligence | -0.20 | -0.20 | 0.874 | 0.754 | -0.09 |
| Perceived Safety | -0.33 | -0.17 | 0.133 | 0.366 | -0.27 |

## Manipulation check and task items

| Item (1–5 agree) | Baseline M (SD) | Improved M (SD) | Mode B / I | p | r_rb |
|---|---|---|---|---|---|
| MC: face changed | 2.94 (0.68) | 4.38 (0.50) | 3 / 4 | < .001 | 1.00 |
| MC: face matched speech | 2.94 (0.44) | 3.38 (0.50) | 3 / 3 | 0.008 | 1.00 |
| MC: face showed emotions | 2.62 (0.50) | 3.94 (0.57) | 3 / 4 | < .001 | 1.00 |
| Task: easy to order | 3.62 (1.50) | 3.75 (1.24) | 5 / 5 | 0.753 | 0.11 |
| Task: robot understood | 3.38 (1.31) | 3.50 (1.15) | 4 / 4 | 0.717 | 0.12 |

## Preference

Preferred improved: 11, baseline: 4, no preference: 1 (binomial test vs 50/50 among those with a preference: p = 0.118).  
Noticed a difference between the conversations: 16 of 16.

Open answers are in `open_answers.csv` (use them for the discussion, and quote them anonymously).

## Interaction logs

One session per participant × condition (the last one with a conversation). Latency = from the end of the participant's speech to the robot's first sentence being queued for speech (includes the 3 s silence timeout). The tag mix should be similar in both conditions: the LLM tags in both, only the improved face shows it.

| Condition | Sessions | Duration s, median | User turns, median | Response latency s, median | Replies with tag | Tag mix | LLM errors |
|---|---|---|---|---|---|---|---|
| Baseline | 16 | 43.1 | 2.0 | 6.86 | 100% | APOLOGETIC 19, PLAYFUL 11, HAPPY 4, SURPRISED 4, NEUTRAL 4 | 0 |
| Improved | 16 | 41.2 | 2.0 | 6.59 | 100% | APOLOGETIC 17, PLAYFUL 14, NEUTRAL 3, HAPPY 3 | 0 |

## Figures

- `fig_godspeed_paired.png`: each participant's two scores per scale
- `fig_godspeed_paired_report.png`: the same without title, larger text, for the report at full width
- `fig_godspeed_differences.png`: improved − baseline per participant
- `fig_checks_paired.png`: manipulation check and task items
