# Session notes: participant P14 (simulated, filled in from the logs)

| | Session 1 | Session 2 |
|---|---|---|
| Condition (from `counterbalancing.csv`) | improved | baseline |
| Order card | A | B |
| Duration (virtual clock, s) | 58.675 | 56.197 |
| Order confirmed by the robot? (Y/N) | Y | Y |
| Stop rule | PLAYFUL tag | PLAYFUL tag |
| Confirmed order correct? (Y/N) | Y | N |
| Missing from the confirmation |  | milk |
| Not ordered but in the confirmation |  | oat |
| Robot asked about extras before confirming | Y | N |
| User turns / robot replies | 3 / 3 | 3 / 3 |
| Expression tags, in order | APOLOGETIC APOLOGETIC PLAYFUL | NEUTRAL APOLOGETIC PLAYFUL |
| Median response latency (s) | 6.89 | 7.39 |
| LLM errors / fallback lines | 0 | 0 |
| Robot greeted correctly? (Y/N) | Y | Y |
| Restarts (R) and why | none | none |
| Transcription errors noticed | 3 of 3 utterances misheard (mean WER 0.764), 0 not transcribed | 3 of 3 utterances misheard (mean WER 0.537), 0 not transcribed |

Confirmation line, session 1: "Medium oat milk latte with vanilla syrup, coming right up!"

Misheard, session 1: "Uh, do you have pumpkin spice latte?" -> "You have pump and space locked in." | "Uh... pumpkin spice. Like, a latte. No? Okay. Then, uh, medium latte. Oat milk, vanilla." -> "of pumpkin spice like a lot. Okay, no. Okay, no." | "Yeah. Latte. Medium, with oat milk and vanilla." -> "Yeah, life in, medium with oatmeal can vanilla."

Confirmation line, session 2: "Large apple pie cappuccino with oat milk and an extra shot is being made!"

Misheard, session 2: "Uh, do you have matcha latte?" -> "Do you have match or latte?" | "No. Uh, cappuccino. Large. Whole milk, and extra shot." -> "No, FPG watch, all note and action." | "Cappuccino. Large, whole milk, extra shot." -> "Appuccino, large, old milk, extra shot."

Valid for analysis? Y (simulated participant)
