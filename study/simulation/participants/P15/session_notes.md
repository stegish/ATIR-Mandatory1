# Session notes: participant P15 (simulated, filled in from the logs)

| | Session 1 | Session 2 |
|---|---|---|
| Condition (from `counterbalancing.csv`) | baseline | improved |
| Order card | B | A |
| Duration (virtual clock, s) | 64.652 | 39.771 |
| Order confirmed by the robot? (Y/N) | Y | Y |
| Stop rule | PLAYFUL tag | PLAYFUL tag |
| Confirmed order correct? (Y/N) | Y | N |
| Missing from the confirmation |  | extra |
| Not ordered but in the confirmation |  |  |
| Robot asked about extras before confirming | Y | Y |
| User turns / robot replies | 3 / 3 | 2 / 2 |
| Expression tags, in order | NEUTRAL APOLOGETIC PLAYFUL | APOLOGETIC PLAYFUL |
| Median response latency (s) | 7.72 | 6.53 |
| LLM errors / fallback lines | 0 | 0 |
| Robot greeted correctly? (Y/N) | Y | Y |
| Restarts (R) and why | none | none |
| Transcription errors noticed | 3 of 3 utterances misheard (mean WER 0.092), 0 not transcribed | 2 of 2 utterances misheard (mean WER 0.144), 0 not transcribed |

Confirmation line, session 1: "A large cappuccino with whole milk and an extra shot — it's being made!"

Misheard, session 1: "Hello, good morning. Before I order, I want to ask, do you have a matcha latte?" -> "Hello, good morning. Before I order, I want to ask, do you have a match a latte?" | "Sorry, I asked about matcha latte, the green tea. Do you have matcha latte, yes or no?" -> "Sorry, I asked about a matcha latte. The green tea. Do you have matcha latte? Yes or no?" | "Okay, no matcha, thank you. Then I would like a large cappuccino with whole milk, and one extra shot of espresso, please." -> "Okay, no match up, thank you, then I would like a large cappuccino with whole milk and one extra shot of espresso, please."

Confirmation line, session 2: "Medium latte, oat milk, going right now!"

Misheard, session 2: "Hello. First I want to ask, do you have a pumpkin spice latte?" -> "Hello, first I want to ask, do you have a pumpkin spice lye?" | "No, thank you, no hot chocolate. I would like a medium latte with oat milk and vanilla syrup, please." -> "No, thank you. No hot chocolate. I would like a medium latte without no cant vanilla syrup. Please."

Valid for analysis? Y (simulated participant)
