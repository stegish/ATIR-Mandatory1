# Impressions: P01

## Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes, a bit. In the second conversation it did more: the ^ ^ eyes with pink cheeks when it said hi, eyebrows tilting when it said they had no matcha, and a wink with the tongue out at the end. In the first one I mostly remember the eyes going round while talking and a smile. I wasn't really watching it closely, I was focused on the order.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 2. Fairly sure, maybe 80%. The first one still had a smile and some eye changes, so it's not completely obvious, but the blush and the wink were only in the second.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly yes. The "oops" face on the matcha thing fitted. The wink with tongue out for confirming a cappuccino was a bit much, more emoji than barista. Not wrong, just a bit cartoonish.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   A little more alive, I suppose. Not more competent. Competence is about getting the order right, and the second one did that, the first didn't. I don't think the face made me trust it more. It is a nice animation, but I know it's a lookup from a label to a sprite.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The waiting. 6-7 seconds per turn is long; in a real café that would feel broken. And the "medium large latte" mistake in the first conversation. That and the fact that the session ended right after, so I couldn't even correct it.

6. **One thing you'd change about the robot.**
   Cut the latency. Then let me correct the order if the confirmation is wrong, before it's "being made".

## Overall experience (in character)
It worked, more or less. Two short exchanges, both ended with a drink being made. The replies were friendly and to the point, which I prefer over chatty. The face is cute but I don't think it matters much for ordering coffee; what matters is speed and getting the order right. First conversation had a confirmation error, second was clean. Decent student project, but the delay needs to go.

## Simulation notes (out of character)
- Traits that drove ratings most: Mikkel's scepticism toward "fake" social robots and his rule of reserving 4s/5s for things that genuinely impressed him. Hence mostly 2-3 on the anthropomorphism/animacy items and 1 on Unconscious–Conscious and Mechanical–Organic (he finds those meaningless for a machine). His efficiency focus made the confirmation error ("medium large latte") and the ~6.5-7 s latency the main drivers of the competence and preference ratings; conversation 2 was preferred mainly because the confirmation was correct, with the livelier face as a secondary reason.
- Confidence: moderately confident a real robotics student like this would answer similarly. A real person might rate the face differences even less (if they mostly listened) or more (if they're a robotics student, they might look at the face more carefully out of professional curiosity).
- Simulation differences: no actual voice or mishearing; I saw three still frames per turn instead of a live animated face, which made it easier to spot distinct expressions (blush, wink, tilted brows) than glancing at a moving face would be. In the text simulation the 6.5 s wait is a number, not felt time, although I tried to weigh it as a persona who would find it annoying.
- Robot behaviour / technical: in conversation 1 the robot confirmed a "Medium large latte" when I ordered a medium. The facilitator ended the session right after that confirmation, so there was no chance to correct it. Matcha reply used "those" (plural) and suggested mocha/flat white, slightly odd but acceptable. The "neutral" condition (conv 1) still showed a smiling mouth and curved/round eye changes between waiting/speaking/after, so it wasn't fully static. Technically, the `say` command in conversation 1, turn 2, ran past the 120 s Bash tool timeout and was moved to the background; it completed normally and the output was intact (robot reported a 6.5 s pause). I used longer timeouts for later commands and had no further problems.
