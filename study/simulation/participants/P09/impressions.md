# Impressions: P09

## Debriefing interview (in character)
1. Before the debriefing, had you noticed anything about the robot's face? What?
   Yeah, in the second one. It had those happy ^^ eyes with little pink cheeks at the start, some eyebrows when it said sorry about the matcha, and it winked with its tongue out when it confirmed the drink. In the first one I mostly remember round eyes and a smile. I wasn't watching it closely, I was focused on ordering.

2. Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?
   Two. Pretty sure, like 85%. The wink and the pink cheeks were obvious. The first one maybe squinted once or twice but I think that was just blinking.

3. Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?
   The sorry face for "we don't have matcha" fit. The wink at the end didn't. It was confidently winking at me while reading back the wrong drink. If a barista grins at you while getting your order wrong, that's worse than just getting it wrong.

4. Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?
   A bit warmer and more alive, sure, it looked more like it was "there". Not more competent though. Competence for me is whether the drink is right, and the face can't fix that. If anything the cute stuff made the mistake stand out more.

5. What else shaped your impression most (the replies, mistakes, the waiting, the voice)?
   The mistakes, by far. "Espresso for matching" and "large espresso with whole milk" instead of a cappuccino. After that the waiting, 5-6 seconds every time is long when you're standing at a counter. The first conversation was short and correct, so I liked it more even though it was plainer.

6. One thing you'd change about the robot.
   Make it get the order right and let me correct it before it says "on the way". Proper read-back, and ask the normal stuff: here or to go, anything else.

## Overall experience (in character)
Interesting from a work angle. It's friendly and quick to talk to, and the first order went fine, but it doesn't really know coffee. Offering espresso as a swap for matcha and turning a cappuccino into a "large espresso with milk" are things a trainee would get told off for. The face is cute and in the second round it felt more alive, but that doesn't matter much if the drink is wrong. My job is safe for now.

## Simulation notes (out of character)
- Traits that drove ratings and choices: Omar being a barista who is "very particular about coffee" and "judges baristas on whether they get the order right" drove the competence/intelligence ratings down hard in conversation 2 (2s), overriding the face being more lively there. The "mostly 3s and 4s, practical and fast" questionnaire style kept everything else in the middle. Being direct and not chatty kept turns short (two turns per conversation).
- Confidence: fairly confident a real person like this would prefer conversation 1 for the same reason (correct order vs. wrong order). The exact animacy/likeability numbers are softer; a real participant might rate the expressive condition higher on likeability than I did.
- Simulation differences: I saw three still frames per turn instead of a live animated face, which makes discrete expressions (wink, pink cheeks) easier to catch and remember than in a live session where you mostly listen. I also could not hear the voice or pause timing directly. The order error in conversation 2 was a confound that dominated my judgement; with voice, a real participant might also have misheard or been misheard more often. The idle/waiting frames in both conversations showed squinted arc eyes, which I read as blinking; a real viewer might have interpreted that differently.
- Buggy/surprising robot behaviour: in conversation 2 the robot said "we only have espresso for matching" (looks like "matcha" was turned into "matching", whether by ASR or the model), then confirmed "Large espresso with whole milk and extra shot" instead of a large cappuccino. The session was ended immediately on that wrong confirmation, so there was no chance to correct it. In conversation 1 the robot's unprompted alternative suggestion ("regular latte with vanilla syrup") happened to match the target order almost exactly, which was a surprising coincidence. Technically, the `say` command that ended conversation 1 exceeded the 120 s tool timeout and was moved to the background, although its output (robot reply plus end-of-conversation message) had already been printed; it later completed with exit code 0. No other harness problems.
