# Findings of the simulated study (main run, N = 16)

> All results come from **16 simulated participants (LLM agents playing personas)**,
> not people. Method and limitations: `../README.md`. Full statistics:
> `analysis/results_simulated/summary.md`. The pilot run (12 agents, no ASR) is in
> `../pilot_v1/` and is not part of these results.

## Questionnaires

| Scale | Baseline M (SD) | Improved M (SD) | Median diff | p (Holm) | r_rb |
|---|---|---|---|---|---|
| Anthropomorphism | 2.53 (0.52) | 2.86 (0.61) | +0.40 | .018 | 0.83 |
| Animacy | 2.92 (0.38) | 3.31 (0.48) | +0.33 | .016 | 0.81 |
| Likeability | 3.64 (0.60) | 3.84 (0.75) | +0.30 | .213 | 0.49 |
| Perceived Intelligence | 2.98 (0.79) | 3.00 (0.74) | −0.20 | .887 | −0.04 |
| Perceived Safety | 3.94 (0.30) | 3.71 (0.34) | −0.33 | .005 | −1.00 |

- **H1 supported** (Anthropomorphism, Animacy). **H2 not supported** (Likeability:
  same direction, not significant). **H3 not supported** (Intelligence unchanged).
- **Perceived Safety** is lower in improved, but only because of the *Still–Surprised*
  item (raw 2.00 → 2.62). *Anxious–Relaxed* is identical (3.75 vs 3.75) and
  *Calm–Agitated* almost so (1.94 vs 2.00). The participants rated the robot's own
  look (raised brows, a SURPRISED expression), not their own feeling of safety. The
  same pattern appeared in the pilot.
- α = .78–.95 for all scales except Perceived Safety (.48–.54).
- **No order or period effects** (all p ≥ .133).
- **Manipulation check:** face changed 2.94 vs 4.38, showed emotions 2.62 vs 3.94
  (both p < .001), matched what it said only 2.94 vs 3.38 (p = .008). All 16 noticed
  a difference, and all 16 named the expressive session correctly in the debriefing,
  with 60–90 % confidence.
- **Task items:** no difference (easy 3.62 vs 3.75; understood 3.38 vs 3.50), with a
  wide spread (SD 1.2–1.5).
- **Preference:** improved 11, baseline 4, none 1 (binomial p = .118).

## What happened in the conversations (32 sessions, 79 utterances, 79 replies)

- **Speech recognition** (robot's own Whisper `tiny.en` on synthetic voices): 69/79
  utterances had at least one word wrong; mean WER .28. "matcha" was recognised in
  6/25 utterances ("match a lot", "matches", "metallate"), "cappuccino" in 10/20
  ("tap your chino", "Capricino", "Captain Geno Lark"), "latte" in 22/56. "pumpkin"
  (17/18) and "extra shot" (18/19) were robust.
- **Order outcome:** 20/32 confirmations were complete and correct, **10 in each
  condition**, so task success is not confounded with the condition. 6 named the
  wrong drink (3 per condition): matcha, espresso, "black medium", "capruca mocha".
  The rest missed or added a size, milk or extra. In 2 sessions the question "do you
  have matcha?" was taken as an order and confirmed.
- The session always ended on the confirmation (protocol), so a wrong order could
  never be corrected. 27/32 confirmations carried the PLAYFUL tag.
- **Tags:** 100 % of replies tagged in both conditions. APOLOGETIC 36, PLAYFUL 25,
  HAPPY 7, NEUTRAL 7, SURPRISED 4. The first reply (the off-menu question) was
  APOLOGETIC in 25/32 sessions.
- **Timing:** median 2 user turns (1–6), median duration 43 s vs 41 s (22–126 s),
  response latency median 6.9 s vs 6.6 s (5.1–9.6 s), no LLM errors.

## Task success matters more than the face (exploratory)

- 10 participants had one correct and one wrong session. Within these, the correct
  session was rated higher on Perceived Intelligence (median +0.6, p = .008), *robot
  understood* (+1.0, p = .008) and *easy to order* (+1.0, p = .016). The face effect
  on Intelligence was zero.
- 8 of these 10 preferred the session with the correct order, whichever condition it
  was in (5 improved, 3 baseline). Of the 6 with the same outcome in both sessions,
  5 preferred the expressive one.

## What the participants said (debriefing interviews)

1. **A bit more alive, not more competent.** Most said the face made the robot "a bit"
   warmer or livelier. Nobody said it seemed more competent: *"A smiling face does not
   make my coffee right"* (P03), *"competence is if it gets my order right"* (P11).
   Several said the face mattered little next to the mistakes and the waiting (P04,
   P06, P14, P15, P16).
2. **Expressions follow the words, not the situation.** The robot winked with its
   tongue out while confirming a *wrong* order (P03, P04, P09) and looked cheerful
   while garbling the order (P07). *"It was confidently winking at me while reading
   back the wrong drink"* (P09); *"if anything the cute stuff made the mistake stand
   out"* (P09); *"they didn't fit what was actually happening"* (P04). The LLM picks
   the expression from the tone of its own sentence. It doesn't know it misheard.
3. **APOLOGETIC on "we don't have it" fit best** (P01, P02, P03, P09, P11, P12, P15).
   **The PLAYFUL wink fit worst:** "a bit much", "cartoonish", "cheeky", "silly"
   (P01, P03, P05, P11, P12, P13).
4. **Expressions can backfire:** P10 found the blushing on "we do love coffee"
   manipulative (*"the moment I decided it was fake"*) and preferred the neutral
   session.
5. **Main complaints:** the 6–9 s wait (almost everyone; *"did it hear me?"*), being
   misunderstood, and no chance to correct the order. Suggestions: read the full order
   back and let the customer confirm (P01, P03, P04, P09, P15), tell a question from an
   order (P04), answer small talk (P05, P12), be honest about being a machine (P10).
6. **The neutral face isn't blank** (P01, P03, P11, P12): the talking mouth sprite
   looks like a smile and the idle eyes change shape, which reduces the contrast
   between conditions.

## Simulation caveats specific to these results

- The expression was noticed by all 16. With a live face during a spoken
  conversation, fewer people might notice it.
- The ASR errors come from clear synthetic voices. Real accents would probably cause
  more of them.
- One agent (P06) saw other participants' running harness commands through `pgrep`
  and reported not using them. The original P16 was excluded (operator error) and
  replaced (`../excluded/`).
