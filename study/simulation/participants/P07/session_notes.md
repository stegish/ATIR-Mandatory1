# Session notes: participant P07 (simulated, filled in from the logs)

| | Session 1 | Session 2 |
|---|---|---|
| Condition (from `counterbalancing.csv`) | baseline | improved |
| Order card | B | A |
| Duration (virtual clock, s) | 72.59 | 65.443 |
| Order confirmed by the robot? (Y/N) | Y | Y |
| Stop rule | PLAYFUL tag | confirmation phrase without PLAYFUL tag |
| Confirmed order correct? (Y/N) | Y | N |
| Missing from the confirmation |  | size |
| Not ordered but in the confirmation |  |  |
| Robot asked about extras before confirming | Y | Y |
| User turns / robot replies | 3 / 3 | 3 / 3 |
| Expression tags, in order | NEUTRAL APOLOGETIC SURPRISED | APOLOGETIC HAPPY APOLOGETIC |
| Median response latency (s) | 7.1 | 7.1 |
| LLM errors / fallback lines | 0 | 0 |
| Robot greeted correctly? (Y/N) | Y | Y |
| Restarts (R) and why | none | none |
| Transcription errors noticed | 3 of 3 utterances misheard (mean WER 0.329), 0 not transcribed | 3 of 3 utterances misheard (mean WER 0.216), 0 not transcribed |

Confirmation line, session 1: "Oh wow, you mean a large cappuccino with whole milk and an extra shot? That’ll be brewed right up! [PLAYFUL] Large cappuccino, whole milk, extra shot — on the way!"

Misheard, session 1: "Hi, thanks! Quick question first, do you have matcha lattes?" -> "Hi, thanks. Quick question first. Do you have much of our teeth?" | "Ha, okay, no matcha then. Then I'll have a large cappuccino with whole milk, and an extra shot please." -> "Hi, okay, no match again. Then I'll have a large cup of gin and with whole milk as an extra shot please." | "Sorry, I said cappuccino, not flat white. A large cappuccino with whole milk and an extra shot, please." -> "Sorry I said Capricino, not flat white. A large Capricino with whole milk as an extra shot, please."

Confirmation line, session 2: "We don't have "lighting" or "boped milk," but I'll make a latte with oat milk and vanilla syrup — stirring it up as you said!"

Misheard, session 2: "Hi! Do you happen to have a pumpkin spice latte?" -> "Hi, do you happen to have a pumpkin spice larty?" | "No worries. Then I'll have a medium latte with oat milk and vanilla syrup, please." -> "No worries, then I'll have a medium-larty with oat milk and for now stir up please." | "Sorry, no extra shot. Just a medium latte with oat milk and vanilla syrup." -> "Sorry, no extra shot. Just a medium lighting with boped milk and another syrup."

Valid for analysis? Y (simulated participant)
