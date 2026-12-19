# Agents' end-of-run reports (main run)

What each simulated participant reported back after finishing (condensed). These are
out-of-character observations, not participant data. Operator notes in *italics*.

| ID | Persona (model) | Order | Report |
|---|---|---|---|
| P01 | Mikkel, sceptical robotics MSc (Opus) | B→I | s1: caramel latte offered for pumpkin spice; confirmed a "Medium large latte", and the session ended before he could correct it. s2 correct. Preferred s2 because it was correct (~80 % sure it was the expressive one). The neutral face "kept a smile". |
| P02 | Sofia, warm exchange student (Opus) | I→B | s1: "no milk or vanilla syrup? That's an espresso with oat milk and whipped cream", correct after one correction. s2: matcha heard as "metallate", clarification ignored, order correct. Preferred s1 (cuter). |
| P03 | Henrik, 58, sceptical clerk (Opus) | B→I | s1: "capricine / capruca mocha", never understood the cappuccino; 6 turns. s2: confirmed "medium espresso with vanilla syrup", with a wink right after the wrong order. Delay grew to 9.5 s. |
| P04 | Aisha, PhD engineer (Opus) | I→B | s1: asked only about matcha; the robot confirmed "Matcha latte, coming right up … extra shot", session over. Suspected the card leaks. *It doesn't: no card in the prompt and history empty; "extra shot" is the model's default extra.* s2 correct. Preferred s2. |
| P05 | Lukas, jokey software student (Sonnet) | B→I | Both correct. Matcha heard as "matches" (espresso offered). Jokes ignored. Preferred s2. |
| P06 | Mei, shy non-native (Sonnet) | I→B | s1 messy: "large", "tech fees", almond milk, ended on "oat milk latte is coming" without size or vanilla. s2 correct. *Ran `pgrep` and saw other participants' commands; reports not using them.* |
| P07 | Jonas, UX researcher (Sonnet) | B→I | s1: order misheard as "gin", flat white offered, correct after repeating. s2: unordered extra shot, "medium-larty", "boped milk". Rated s2 friendlier and preferred it. |
| P08 | Karen, warm teacher (Sonnet) | I→B | s1 correct (matcha heard as "matches"). s2 confirmed "your black medium", wrong, and the session ended. |
| P09 | Omar, barista-engineer (Opus) | B→I | s1 correct. s2: "we only have espresso for matching", then confirmed "large espresso with whole milk and extra shot" with a wink. Preferred s1 because it was correct. |
| P10 | Freja, ethics-minded (Opus) | I→B | Both correct. s1: "do you actually like coffee?" → "we do love it… runs on passion" with a blush; rated s1 low on naturalness and likeability, preferred the neutral s2. "larty", "your art team is brewing". |
| P11 | Tomás, hurried postdoc (Opus) | B→I | s1: "match" heard; the robot invented and confirmed "small matcha latte with oat milk, extra shot and caramel", so the cappuccino was never ordered. s2 correct. Preferred s2. |
| P12 | Ingrid, 63, retired nurse (Opus) | I→B | Both taken first time. s1: "green tea latte" for matcha. s2 confirmation left out the size. Small talk ignored. Preferred s1. |
| P13 | Amara, public-health MSc (Sonnet) | B→I | Both correct. "We're all about coffee and treats, not art". Preferred s2. |
| P14 | Rasmus, shy CS freshman (Sonnet) | I→B | s1 correct ("pumps or cups"). s2: misheard several times, an unrequested oat latte, said it didn't understand, then confirmed an "apple pie cappuccino with oat milk". Mostly middle ratings; preferred s1. |
| P15 | Elena, lab technician (Sonnet) | B→I | s1: matcha question ignored at first, then correct. s2: "pumpkin spice lye", hot chocolate offered, confirmed without vanilla. No preference. |
| P16 | Pieter, sports-science MSc (Sonnet, replacement) | I→B | s1 correct in 2 turns. s2: kept pushing caramel after he said vanilla, "coconut isn't an extra", "oatmeal quickener", 4 turns. Preferred s1. |

**Common to all:** no harness or LLM errors in the analysed sessions, and a latency of
6–9 s. With 16 agents in parallel, about half had a `say` command exceed the 120 s
tool timeout while queueing for the shared robot. It completed normally, the
measured latencies don't include queueing, and no data were lost. *The original P16
killed one such command and a facilitator-rule error followed, so that participant
was excluded and replaced (`../excluded/README.md`).*
