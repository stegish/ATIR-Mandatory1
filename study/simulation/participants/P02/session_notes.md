# Session notes: participant P02 (simulated, filled in from the logs)

| | Session 1 | Session 2 |
|---|---|---|
| Condition (from `counterbalancing.csv`) | improved | baseline |
| Order card | A | B |
| Duration (virtual clock, s) | 68.527 | 43.976 |
| Order confirmed by the robot? (Y/N) | Y | Y |
| Stop rule | PLAYFUL tag | confirmation phrase without PLAYFUL tag |
| Confirmed order correct? (Y/N) | Y | Y |
| Missing from the confirmation |  |  |
| Not ordered but in the confirmation |  |  |
| Robot asked about extras before confirming | N | N |
| User turns / robot replies | 3 / 3 | 2 / 2 |
| Expression tags, in order | APOLOGETIC NEUTRAL PLAYFUL | APOLOGETIC HAPPY |
| Median response latency (s) | 6.79 | 7.08 |
| LLM errors / fallback lines | 0 | 0 |
| Robot greeted correctly? (Y/N) | Y | Y |
| Restarts (R) and why | none | none |
| Transcription errors noticed | 2 of 3 utterances misheard (mean WER 0.071), 0 not transcribed | 2 of 2 utterances misheard (mean WER 0.16), 0 not transcribed |

Confirmation line, session 1: "Medium latte with oat milk and vanilla syrup, coming right up!"

Misheard, session 1: "Oh no, that's okay, don't worry! Maybe next time. Then I would like a medium latte, please, with oat milk and vanilla syrup." -> "Oh no, that's okay, don't worry. Maybe next time, then I would like a medium latte. Please, without milk and vanilla syrup." | "No no, sorry, maybe I said it bad. I want the latte WITH oat milk, and WITH vanilla syrup. Medium. No whipped cream, please." -> "No, no, sorry. Media said it bad. I wut the latte with oat milk. And with vanilla syrup. Medium, no whipped cream, please."

Confirmation line, session 2: "A large cappuccino with whole milk and an extra shot is being made!"

Misheard, session 2: "Ciao again! Hello! So, I wanted to ask, do you have matcha latte? I love matcha." -> "Ciao again. Hello. So I wanted to ask, do you have metallate? I love metcha." | "Metallate! Ha, no, matcha, the green tea one. But it's fine, no problem. So can I have a large cappuccino, please, with whole milk and one extra shot of espresso?" -> "Medlate, hot no matcha, the green T1, but it's fine, no problem. So can I have a large cappuccino? Please, with whole milk and one extra shot of espresso."

Valid for analysis? Y (simulated participant)
