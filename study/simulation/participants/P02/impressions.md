# Impressions: P02

## Debriefing interview (in character)
1. Before the debriefing, had you noticed anything about the robot's face? What?
   Yes! In the first one I saw the little pink cheeks when it said hello, like it was shy or happy, and when it said sorry about the pumpkin spice the eyebrows went a bit sad. And at the end it winked at me with the tongue out, I laughed. In the second one it was smiling and blinking but I didn't see those special things, I wrote that in my notes already.

2. Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?
   The first one, for sure. Like 90%. The wink I would not forget.

3. Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?
   Mostly yes. The sorry face with no pumpkin spice was perfect. The wink at the end when it said "coming right up" was a bit cheeky but cute, it fit like a friendly barista. Only one strange thing: when it understood my order completely wrong (no milk, whipped cream...) it looked happy and confident, so I thought "ok, it really believes this", ahah. But that is not the face's fault.

4. Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?
   Warmer and more alive, definitely. With the blush and the wink it felt like it had a little personality, like it was a character. Not more competent, because in the first one it actually made the mistake. And not creepy at all, it is too cute to be creepy.

5. What else shaped your impression most (the replies, mistakes, the waiting, the voice)?
   The waiting, a little, because every time it was like seven seconds of silence and I was thinking "did it hear me?". And the mistakes, but they were funny, "metallate" ahaha. The replies were always short and kind, I liked that. Also it always suggested mocha, I think it is its favourite.

6. One thing you'd change about the robot.
   Make it answer faster! And maybe when I say "no, matcha, the green tea one" it should say "ah, matcha! sorry, we don't have it" so I know it understood me.

## Overall experience (in character)
It was really fun, honestly. I never talked to a robot before and I was a bit excited, and it was so cute with the little blue dot face. The first time it got my order wrong and I thought it was my English, but when I said it again slowly it was fine. The second time was faster and easier, but I liked the first one more because the face did more things and it felt like it was really reacting to me. If there was a robot like this in a real café I would go there just to say hello to it.

## Simulation notes (out of character)
- Persona traits that drove ratings: Sofia's generosity on scales (she leans positive and avoids bad marks) kept likeability/friendliness at 5 in both sessions, and her delight in cuteness drove the preference for session 1 despite its misunderstanding. Her "maybe it's my English" attitude made her blame herself for the session-1 error, so competence/understanding ratings were only lowered slightly (3-4) rather than heavily penalised. The plainer face in session 2 lowered lifelike/lively/emotion items by about one point.
- Confidence: moderately high that a real warm, extraverted, robot-enthusiastic participant would answer similarly (high likeability in both, preference for the more expressive session). A real person might instead prefer session 2 because the order went through first time; that was a close call.
- Simulation differences: I read text instead of hearing a TTS voice, so voice quality had no effect. The face was seen as three static snapshots per turn rather than live animation, which makes the distinctive expressions (blush, wink, sad brows) easier to pick out than they might be in real time while also listening. The harness did produce what looks like speech-recognition noise ("metallate" for "matcha", and in session 1 an inverted reading of "with oat milk and vanilla syrup"), so mishearing was partially simulated. Turn-taking was strict (one utterance, then wait), with no interruptions or overlapping speech.
- Buggy/surprising: In session 1 the robot replied "medium latte, no milk or vanilla syrup? That's an espresso with oat milk and whipped cream on top!", which is self-contradictory and added whipped cream that nobody asked for. The first pumpkin-spice reply described mocha as "spiced with vanilla syrup", which is odd. In session 2 it did not acknowledge the "matcha, the green tea one" clarification. In both sessions it suggested mocha as the alternative. Technically: one `say` call in session 1 took longer than the 120 s Bash default timeout and was moved to the background, even though the harness reported a ~6.5 s robot pause. I waited for it to finish before sending the next utterance, so turns did not overlap. Later calls were run with a longer timeout and completed normally.
