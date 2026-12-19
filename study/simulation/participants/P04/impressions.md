# Impressions: P04

## Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   A little. In the first conversation I think it winked at me while it was talking, and there was some pink on the face, like blushing cheeks or a tongue. In the second one it mostly had round eyes and a moving mouth. I wasn't looking at the face much, though. I was focused on whether it got my order right.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 1. I'm fairly sure, maybe 75%, because of the wink and the pink bits. The second one looked friendly but plain.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   They fit the tone, which was cheerful, "coming right up". But they didn't fit what was actually happening. It winked and looked pleased with itself right when it had got my order wrong. It turned my question into an order and added an extra shot I never asked for. Looking cheeky at that moment made it a bit worse, not better.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)?**
   Not much. It was cute and maybe a little livelier, but it didn't make the robot seem more competent, and competence is what I care about from a barista. Whether it understands me matters much more than the face.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   Mainly the mistake in the first conversation. It didn't answer my question and ended on the wrong drink. After that, the waiting: 6 to 7 seconds before every answer feels long when you're sitting there wondering whether it heard you. The second conversation was simply correct and efficient, so I liked that one more.

6. **One thing you'd change about the robot.**
   Make it read the order back and ask "is that right?" before it finishes, and make it tell a question apart from an order.

## Overall experience (in character)
A quick, mostly pleasant experience. The robot is friendly and the voice and tone are fine, but the first conversation was frustrating: I asked whether they had matcha and it immediately "made" me a matcha latte with an extra shot, and the session ended before I could correct it. The second time I was more careful to say I was only asking, and it worked: it answered, suggested an alternative and confirmed my order correctly. If it always worked like the second time, I'd happily use it. The face is a nice touch but not what matters to me.

## Simulation notes (out of character)
- **Persona traits that drove ratings and choices:** Aisha's focus on competence and clarity over charm, plus her conscientiousness. Her Form 2 ratings follow mostly from whether the order was understood: conversation 1 got low competence, ease and understanding scores (1 to 2), and conversation 2 got 4s and 5s. Friendliness and kindness stayed at 4 in both. I kept her ratings of the face fairly low because the persona isn't someone who studies the face. Her "calm, polite, efficient" style shaped what she said: short, complete, courteous sentences, and in conversation 2 she said explicitly that she wasn't ordering yet. That was a learning effect from conversation 1, so it's an order effect that confounds the comparison.
- **Confidence:** Moderately high that a real person like this would prefer conversation 2 and rate it as more competent. A real participant would likely be at least as annoyed by conversation 1. Some might have tried to correct the robot if the facilitator hadn't ended the session. Confidence is lower for the face items (q27–q29), because I only saw three still frames per turn, not a live animation.
- **Simulation vs. reality:** With text instead of voice there was no real mishearing, and I never heard the voice. Snapshots let me see "while it spoke" frames that a person watching live might catch or miss. Seeing them as discrete frames probably made the wink and blush in session 1 more noticeable than they would be in real time. On the other hand, a live viewer would see continuous motion and might notice expressions more in both sessions. The "while you waited" frames in both sessions showed happy, squinted arc eyes, which made the neutral condition look less neutral than I expected (this may be the idle or blink pose).
- **Buggy or surprising behaviour:**
  1. **Conversation 1 ended after a single participant turn on a false confirmation.** I only asked "do you have a matcha latte?" The robot answered "Matcha latte, coming right up with that earthy swirl — extra shot it is!", and the facilitator ended the session as if the order had been confirmed. The participant never placed the actual card order (large cappuccino, whole milk, extra shot), so the session 1 data reflect a robot failure plus an early stop, not a normal ordering interaction.
  2. **"Extra shot" appeared in the robot's reply although I never said it.** It is part of the order card, so either the robot's context or the end-of-conversation logic can somehow see the card, or it's a coincidental hallucination. Worth checking.
  3. **Harness timing:** in conversation 2, my first `say` command didn't return within 120 s and was moved to the background by the tool, even though the harness reported only a 6.5 s pause before the robot answered. The reply did arrive correctly in the end, and the second `say` (run with a longer timeout) returned normally.
  4. The robot never asked a confirmation question ("is that correct?") in either session; it only stated the order. The session ends as soon as the robot states an order, which gives participants no chance to correct it.
