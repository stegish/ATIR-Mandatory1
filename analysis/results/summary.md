# Results

Participants with both sessions: **N = 7**
Order: baseline first: 4, improved first: 3

## Participants

Age: M = 25.9, SD = 4.0, range 21–33.  Gender: man 4, woman 3.

| Item (1–5) | Median | M | SD |
|---|---|---|---|
| Comfort with English | 4.0 | 4.14 | 0.69 |
| AI chatbot use | 4.0 | 4.00 | 0.82 |
| Voice assistant use | 2.0 | 2.14 | 1.07 |
| Experience with robots | 1.0 | 1.29 | 0.49 |
| Programming experience | 2.0 | 2.29 | 1.50 |

| NARS subscale (1–5, higher = more negative) | M | SD | Median | α |
|---|---|---|---|---|
| S1 (interaction situations) | 2.26 | 0.50 | 2.33 | 0.87 |
| S2 (social influence) | 2.77 | 0.45 | 2.80 | 0.82 |
| S3 (emotions in interaction) | 3.00 | 0.00 | 3.00 | – |
| Total | 2.60 | 0.36 | 2.64 | 0.84 |

## Godspeed

Scale score = mean of items (1–5). Perceived Safety items *Calm–Agitated* and *Still–Surprised* reverse-coded. Wilcoxon signed-rank test (improved vs baseline), effect size = matched-pairs rank-biserial r (positive = higher in improved), p Holm-corrected across the five scales.

### Descriptives

| Scale | Condition | M | SD | Median | Mode (items) | α |
|---|---|---|---|---|---|---|
| Anthropomorphism | Baseline | 3.06 | 0.54 | 3.20 | 3 | 0.84 |
| Anthropomorphism | Improved | 3.69 | 0.76 | 4.00 | 4 | 0.92 |
| Animacy | Baseline | 2.86 | 0.49 | 3.00 | 3 | 0.81 |
| Animacy | Improved | 3.24 | 0.46 | 3.00 | 3 | 0.79 |
| Likeability | Baseline | 3.14 | 0.90 | 2.80 | 3 | 0.96 |
| Likeability | Improved | 3.34 | 0.74 | 3.20 | 3 | 0.93 |
| Perceived Intelligence | Baseline | 2.69 | 0.41 | 2.60 | 3 | 0.83 |
| Perceived Intelligence | Improved | 2.66 | 0.47 | 2.40 | 3 | 0.85 |
| Perceived Safety | Baseline | 3.90 | 0.37 | 4.00 | 4 | 0.58 |
| Perceived Safety | Improved | 3.62 | 0.45 | 3.67 | 3 | 0.63 |

### Paired tests

| Scale | Median diff | W | n≠0 | p | r_rb | p (Holm) |
|---|---|---|---|---|---|---|
| Anthropomorphism | 0.60 | 0.0 | 7 | 0.016 | 1.00 | 0.078 |
| Animacy | 0.50 | 1.0 | 6 | 0.062 | 0.90 | 0.250 |
| Likeability | 0.20 | 5.0 | 6 | 0.344 | 0.52 | 0.688 |
| Perceived Intelligence | 0.00 | 3.0 | 3 | 1.000 | 0.00 | 1.000 |
| Perceived Safety | -0.33 | 0.0 | 4 | 0.125 | -1.00 | 0.375 |

### Order and period checks

If the improved − baseline difference depends on which came first, or if session 2 is rated differently regardless of condition, part of the effect may be order/novelty rather than the faces.

| Scale | Median diff, baseline first | Median diff, improved first | Order effect p (Mann–Whitney) | Session 2 vs 1 p | Session 2 vs 1 r_rb |
|---|---|---|---|---|---|
| Anthropomorphism | 0.60 | 0.80 | 0.719 | 0.984 | 0.04 |
| Animacy | 0.50 | 0.50 | 1.000 | 0.969 | 0.10 |
| Likeability | 0.00 | 0.40 | 0.629 | 0.594 | -0.29 |
| Perceived Intelligence | 0.00 | 0.00 | 0.693 | 0.750 | 0.50 |
| Perceived Safety | -0.17 | -0.33 | 0.852 | 1.000 | 0.00 |

## Manipulation check and task items

| Item (1–5 agree) | Baseline M (SD) | Improved M (SD) | Mode B / I | p | r_rb |
|---|---|---|---|---|---|
| MC: face changed | 3.00 (0.82) | 4.43 (0.79) | 3 / 5 | 0.016 | 1.00 |
| MC: face matched speech | 2.86 (0.90) | 4.29 (0.76) | 2 / 4/5 | 0.125 | 1.00 |
| MC: face showed emotions | 2.57 (0.79) | 4.00 (0.82) | 2 / 4 | 0.016 | 1.00 |
| Task: easy to order | 3.57 (0.98) | 3.71 (0.76) | 4 / 3/4 | 1.000 | 0.05 |
| Task: robot understood | 3.29 (0.95) | 3.43 (1.13) | 4 / 4 | 1.000 | 0.07 |

## Preference

Preferred improved: 5, baseline: 2, no preference: 0 (binomial test vs 50/50 among those with a preference: p = 0.453).  
Noticed a difference between the conversations: 7 of 7.

Open answers are in `open_answers.csv` (use them for the discussion, and quote them anonymously).

## Interaction logs

One session per participant × condition (the last one with a conversation). Latency = from the end of the participant's speech to the robot's first sentence being queued for speech (includes the 3 s silence timeout). The tag mix should be similar in both conditions: the LLM tags in both, only the improved face shows it.

| Condition | Sessions | Duration s, median | User turns, median | Response latency s, median | Replies with tag | Tag mix | LLM errors |
|---|---|---|---|---|---|---|---|
| Baseline | 7 | 44.1 | 2.0 | 6.93 | 100% | APOLOGETIC 8, PLAYFUL 6, HAPPY 2, SURPRISED 1, NEUTRAL 1 | 0 |
| Improved | 7 | 42.8 | 2.0 | 6.81 | 100% | APOLOGETIC 8, PLAYFUL 6, NEUTRAL 2, HAPPY 2, SURPRISED 1 | 0 |

## Figures

- `fig_godspeed_paired.png`: each participant's two scores per scale
- `fig_godspeed_paired_report.png`: the same without title, larger text, for the report at full width
- `fig_godspeed_differences.png`: improved − baseline per participant
- `fig_checks_paired.png`: manipulation check and task items
