# Simulated participants: notes, free-text answers and debriefing

LLM agents playing personas, not human participants. Everything below was written in character, except the *Simulation notes* sections.

## P01: Mikkel (agent model: opus)

Order: baseline (card A) → improved (card B)

### Notes after conversation 1

# Notes, conversation 1 (P01)

- Short. Two turns and done, which is fine by me.
- Pumpkin spice: said no, suggested caramel latte instead. Reasonable answer, no fuss.
- Confirmation said "medium large latte". Which one is it? Probably just a glitch in the generation, but in a real café I'd want to correct that, and the conversation was ended before I could.
- 6-7 seconds before every answer. Too long. You start wondering if it heard you.
- Face: cyan LED dots, eyes go round when it talks, curved "happy" eyes in between. Smiley mouth. Looks nice enough, but it's basically a screensaver. Didn't really register as emotions.
- Friendly tone, nothing more. Did the job, mostly.

### Notes after conversation 2

# Notes, conversation 2 (P01)

- Same flow: ask about matcha, it says no, I order, done. Three turns.
- Matcha: "Oops, we don't have those", then suggested mocha or flat white. Not exactly matcha alternatives, but ok.
- Confirmation was correct this time. Large cappuccino, whole milk, extra shot. No "medium large" nonsense.
- Still ~6.5 s before each reply. Same complaint as before.
- Face did more this time, I think. Little ^ ^ eyes with pink cheeks at the greeting, some tilted eyebrows on the "oops", and a wink with the tongue out at the end. Cute. Bit gimmicky. But it looked less like a screensaver than the first time.
- Overall: did its job. Fine.

### Final form

- Preferred: **2**. It got my order right. In the first one it confirmed a "medium large" latte, which is not a size. The face was also a bit more lively in the second one, but that is secondary.
- Noticed a difference: **yes**. The face did more in the second conversation: blushing cheeks, apologetic eyebrows when it said they had no matcha, a wink at the end. In the first it mostly just smiled and opened its eyes when talking. Also the first confirmation had an error, the second was correct.
- Comments: The waiting time before each answer (6-7 seconds) is too long. You start to think it did not hear you. Otherwise it works for a simple order.


### Debriefing interview (in character)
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

### Overall experience (in character)
It worked, more or less. Two short exchanges, both ended with a drink being made. The replies were friendly and to the point, which I prefer over chatty. The face is cute but I don't think it matters much for ordering coffee; what matters is speed and getting the order right. First conversation had a confirmation error, second was clean. Decent student project, but the delay needs to go.

### Simulation notes (out of character)
- Traits that drove ratings most: Mikkel's scepticism toward "fake" social robots and his rule of reserving 4s/5s for things that genuinely impressed him. Hence mostly 2-3 on the anthropomorphism/animacy items and 1 on Unconscious–Conscious and Mechanical–Organic (he finds those meaningless for a machine). His efficiency focus made the confirmation error ("medium large latte") and the ~6.5-7 s latency the main drivers of the competence and preference ratings; conversation 2 was preferred mainly because the confirmation was correct, with the livelier face as a secondary reason.
- Confidence: moderately confident a real robotics student like this would answer similarly. A real person might rate the face differences even less (if they mostly listened) or more (if they're a robotics student, they might look at the face more carefully out of professional curiosity).
- Simulation differences: no actual voice or mishearing; I saw three still frames per turn instead of a live animated face, which made it easier to spot distinct expressions (blush, wink, tilted brows) than glancing at a moving face would be. In the text simulation the 6.5 s wait is a number, not felt time, although I tried to weigh it as a persona who would find it annoying.
- Robot behaviour / technical: in conversation 1 the robot confirmed a "Medium large latte" when I ordered a medium. The facilitator ended the session right after that confirmation, so there was no chance to correct it. Matcha reply used "those" (plural) and suggested mocha/flat white, slightly odd but acceptable. The "neutral" condition (conv 1) still showed a smiling mouth and curved/round eye changes between waiting/speaking/after, so it wasn't fully static. Technically, the `say` command in conversation 1, turn 2, ran past the 120 s Bash tool timeout and was moved to the background; it completed normally and the output was intact (robot reported a 6.5 s pause). I used longer timeouts for later commands and had no further problems.

---

## P02: Sofia (agent model: opus)

Order: improved (card A) → baseline (card B)

### Notes after conversation 1

# Notes conversation 1

- So cute!! The face is little blue dots, like a lamp, and when it said hello it had happy eyes and pink cheeks, like blushing. I said "you are so cute" before anything else, oops.
- No pumpkin spice latte (sad, it is December, ok fair). It made a little sorry face I think, and offered me a mocha instead, which was kind.
- Then it understood my order wrong! It said "no milk or vanilla syrup" and something about espresso and whipped cream?? I thought maybe my English was the problem so I said it again more slow, and then it was perfect.
- At the end it did a wink with the tongue out, I laughed.
- The waiting before it answers is a bit long, I was not sure if it heard me. But ok, the facilitator told us.
- In general very friendly, like a nice barista, just a little bit confused one time.

### Notes after conversation 2

# Notes conversation 2

- This time it was super quick, it got my cappuccino right the first time, large, whole milk, extra shot, perfect.
- Funny moment: I asked for matcha latte and it said "we don't serve metallate" ahaha. Metallate! I explained it is the green tea one but it didn't really say anything about it, it just made my cappuccino. Again it offered mocha, it really likes mocha this robot.
- The face was still cute, smiling and blinking, but I think less expressions than the first time? I don't remember the pink cheeks or the wink this time. Maybe I was just more concentrated on the order.
- The waiting is still a bit long before it talks, I always want to say "hello? are you there?"
- Easier to order, but it felt a little bit less... playful? Still nice.

### Final form

- Preferred: **1**. The first one felt more cute and alive, it made a sorry face and blushed and even winked at me at the end! It did understand my order wrong one time, but I liked it more as a 'person'. The second was easier but a little more plain.
- Noticed a difference: **yes**. In the first one the face did more things I think (pink cheeks, wink, a sad face when it didn't have the pumpkin spice). The second one it got my order right immediately but heard 'metallate' instead of matcha, haha.
- Comments: Very cute and friendly robot! Only the waiting before it answers is a bit long, and it always suggests mocha :)


### Debriefing interview (in character)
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

### Overall experience (in character)
It was really fun, honestly. I never talked to a robot before and I was a bit excited, and it was so cute with the little blue dot face. The first time it got my order wrong and I thought it was my English, but when I said it again slowly it was fine. The second time was faster and easier, but I liked the first one more because the face did more things and it felt like it was really reacting to me. If there was a robot like this in a real café I would go there just to say hello to it.

### Simulation notes (out of character)
- Persona traits that drove ratings: Sofia's generosity on scales (she leans positive and avoids bad marks) kept likeability/friendliness at 5 in both sessions, and her delight in cuteness drove the preference for session 1 despite its misunderstanding. Her "maybe it's my English" attitude made her blame herself for the session-1 error, so competence/understanding ratings were only lowered slightly (3-4) rather than heavily penalised. The plainer face in session 2 lowered lifelike/lively/emotion items by about one point.
- Confidence: moderately high that a real warm, extraverted, robot-enthusiastic participant would answer similarly (high likeability in both, preference for the more expressive session). A real person might instead prefer session 2 because the order went through first time; that was a close call.
- Simulation differences: I read text instead of hearing a TTS voice, so voice quality had no effect. The face was seen as three static snapshots per turn rather than live animation, which makes the distinctive expressions (blush, wink, sad brows) easier to pick out than they might be in real time while also listening. The harness did produce what looks like speech-recognition noise ("metallate" for "matcha", and in session 1 an inverted reading of "with oat milk and vanilla syrup"), so mishearing was partially simulated. Turn-taking was strict (one utterance, then wait), with no interruptions or overlapping speech.
- Buggy/surprising: In session 1 the robot replied "medium latte, no milk or vanilla syrup? That's an espresso with oat milk and whipped cream on top!", which is self-contradictory and added whipped cream that nobody asked for. The first pumpkin-spice reply described mocha as "spiced with vanilla syrup", which is odd. In session 2 it did not acknowledge the "matcha, the green tea one" clarification. In both sessions it suggested mocha as the alternative. Technically: one `say` call in session 1 took longer than the 120 s Bash default timeout and was moved to the background, even though the harness reported a ~6.5 s robot pause. I waited for it to finish before sending the next utterance, so turns did not overlap. Later calls were run with a longer timeout and completed normally.

---

## P03: Henrik (agent model: opus)

Order: baseline (card B) → improved (card A)

### Notes after conversation 1

# Notes, conversation 1 (P03)

Did not get my coffee. I asked for cappuccino maybe five times and it kept saying "mocha", "capruca mocha", something like that. I said no chocolate, it said ok, mocha without chocolate. That is not a cappuccino.

Funny thing: it told me it makes cappuccinos, right after it said it doesn't have one. So it does not listen, or it does not hear my English. Probably both.

Matcha question was fine, it said no quick. But then it tried to sell me a mocha. I did not ask for a suggestion.

Long wait every time. 7, 8, 9 seconds of silence. In a real café I am gone by now.

The face: blue dots, two eyes and a mouth. It looked happy the whole time, smiling, also while it got everything wrong. A bit silly. The voice was clear enough.

A human barista would have understood "cappuccino" the first time.

### Notes after conversation 2

# Notes, conversation 2 (P03)

Quicker this time. Two questions and finished. Good.

But wrong again. I said latte, medium, oat milk, vanilla. It said "medium espresso with vanilla syrup". Espresso with vanilla? No oat milk. Then the lady came in and said finished. So now I get the wrong coffee and nobody checks.

Pumpkin spice: it said no and offered a normal latte. Fine, I wanted that anyway.

The face did more this time I think. Some pink dots on the cheeks at the start, it looked a bit sad when it said no pumpkin, and at the end it winked at me with a tongue out. Like a cartoon for children. When it has just got my order wrong, winking is not what I want.

Still the long pauses before it talks. Same voice.

### Final form

- Preferred: **2**. It was faster. Both times it got my order wrong, but the second time I did not have to repeat myself five times.
- Noticed a difference: **yes**. First time it did not understand cappuccino at all and kept saying mocha. Second time the face did more things, pink cheeks, a sad look, it winked at the end. Also shorter.
- Comments: Too slow to answer, and it does not listen. It says 'got it' when it has not got it. I prefer a person behind the counter.


### Debriefing interview (in character)
1. Before the debriefing, had you noticed anything about the robot's face? What?
   A little. Blue dots, eyes and a mouth. It smiled all the time. In the second one there were pink dots on the cheeks, and at the end it winked and put the tongue out. That I noticed, because it was strange.

2. Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?
   The second. Quite sure, maybe 80 percent. The first one also smiled, but it was the same smile the whole time.

3. Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?
   When it said no pumpkin spice it looked a bit sorry. That was ok, I suppose. But the wink at the end was wrong. It had just made my order wrong, espresso instead of latte, and then it winks at me like it did something clever.

4. Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?
   Not much. Maybe a bit more alive, a bit more like a cartoon. It does not make it more competent. A smiling face does not make my coffee right. If anything it is a bit childish.

5. What else shaped your impression most (the replies, mistakes, the waiting, the voice)?
   The mistakes. First time it could not understand "cappuccino". Mocha, mocha, mocha. And the waiting, seven, eight, nine seconds before every answer. The voice was fine.

6. One thing you'd change about the robot.
   It must repeat the order back correctly before it says "got it". And answer faster.

### Overall experience (in character)
I came because my colleague asked. It was ok, not long. But I would not use this robot in a real café. Two coffees, two wrong orders. The first time I almost lost my patience, it kept offering me mocha when I said cappuccino very clear, and it even said it makes cappuccinos. The second time was quicker but still wrong, and then it winked at me. The face is a nice toy, but I want my coffee. I prefer a person.

### Simulation notes (out of character)
- Traits that drove ratings and choices: Henrik's scepticism toward robots/AI, impatience with wasted time, and his habit of ticking the middle on the "silly" anthropomorphism pairs (Mechanical-Organic, Dead-Alive, Still-Surprised). Competence/intelligence ratings were driven almost entirely by the order errors, so they were low in both sessions; session 2 got slightly higher ratings mainly because it was shorter and less frustrating, with only small bumps on "lively" and the face-related items (q27, q29). Form 3 preference for conversation 2 came from speed, not from the face.
- Confidence: moderately high that a real reluctant, sceptical 58-year-old administrator would answer in this direction: low competence, middling animacy, mildly positive "friendly", preference for the shorter interaction. Less sure about the exact face items. A real person this busy and uninterested might not have noticed the wink or the pink cheeks at all. Seeing snapshot frames labelled "while it spoke" makes expressions more noticeable than glancing at a live face.
- Simulation differences: speech was passed as text, so I could not show a real accent. Still, the robot's replies ("capricine mocha", "Capuchinum", "capruca mocha") look like simulated or real mishearing of "cappuccino", possibly mixed with the model sticking to its earlier mocha suggestion. Snapshots also let me compare frames side by side, which a live participant cannot do. The 6-9.5 s waits were only imagined, which probably weakens how annoying they would really be.
- Buggy or surprising behaviour:
  - Session 1: after "no Capuchinum on the menu" the robot said "I only make drinks from the standard menu like lattes or cappuccinos", which contradicts itself. It kept attaching "mocha" to every cappuccino attempt even after an explicit "no mocha, no chocolate", and its final confirmation was "large capruca mocha without chocolate", which is wrong. The session ended at roughly the 3-minute mark without a correct order.
  - Session 2: the robot confirmed "medium espresso with vanilla syrup", dropping both "latte" and "oat milk", and the facilitator ended the conversation on that wrong confirmation. That looks like the end-of-order detection fires on any confirmation, whether or not it is correct.
  - Response latency grew over session 1 (6 s, then 7, 7.5, 8, 8.5 and 9.5 s).
  - In the "neutral" session the face still smiles (closed arc eyes while waiting, open mouth while speaking), so the neutral baseline reads as friendly or happy, not blank.
  - In session 2 the wink with a pink tongue appeared on a wrong-order confirmation, which felt out of place.
  - Technical: the `say` command for the third turn of session 1 ran past the 120 s Bash tool timeout and was moved to the background, even though the harness reported a ~7 s robot latency, so the harness call itself took much longer than the simulated wait. It finished fine. I used longer timeouts after that and had no more problems.

---

## P04: Aisha (agent model: opus)

Order: improved (card B) → baseline (card A)

### Notes after conversation 1

# Notes, conversation 1 (P04)

- Very short. I only asked whether they had a matcha latte, and it went straight to "matcha latte coming right up, extra shot it is" and then the session was over. I never got to give my actual order (large cappuccino, whole milk, extra shot).
- So it took a question as an order, and it added an extra shot I hadn't mentioned. Strange. I don't know where that came from.
- It never answered the question (yes/no), and it didn't read the order back or ask whether it had it right. I'd have corrected it straight away if I'd had the chance.
- Friendly enough. Upbeat greeting, cheerful tone. The face was smiley, and I think it winked at me while it spoke. Cute, but I'd have preferred it got the order right.
- About 6 seconds of waiting before it answered, which feels long when you're just sitting there.
- Overall: nice manner, but it didn't do the one thing it's there for.

### Notes after conversation 2

# Notes, conversation 2 (P04)

- Much better. After last time I said up front that I was only asking a question and not ordering yet. It answered properly: no pumpkin spice, and it offered a classic latte instead. Fair enough.
- Then I gave my order in one go (medium latte, oat milk, vanilla syrup), and it read it back correctly: "medium oat milk latte with vanilla syrup, coming right up." That's all I need.
- Still a 6 to 7 second pause before each answer, and once it felt longer than that. It's a bit awkward to sit there not knowing whether it heard you.
- The face looked pleasant and smiley, with the mouth moving while it talked. I didn't really notice it doing anything in particular this time; I was paying more attention to whether it got the order right.
- Same cheerful tone as before. Efficient. I'd use it.

### Final form

- Preferred: **2**. In the second one it actually answered my question (no pumpkin spice, offered a latte instead) and then read my order back correctly. In the first one it took my question about matcha as an order, added an extra shot I never asked for, and I never got to order my cappuccino.
- Noticed a difference: **yes**. Mainly how well it understood me. The first time it jumped to a wrong order; the second time it was accurate. I think the face was a bit more animated in the first one (I think it winked at me), but I wasn't paying much attention to it.
- Comments: Friendly and pleasant voice and tone. The pause before each answer is a bit long. It should confirm the order and ask 'is that right?' before finishing, so you can correct it if it misheard.


### Debriefing interview (in character)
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

### Overall experience (in character)
A quick, mostly pleasant experience. The robot is friendly and the voice and tone are fine, but the first conversation was frustrating: I asked whether they had matcha and it immediately "made" me a matcha latte with an extra shot, and the session ended before I could correct it. The second time I was more careful to say I was only asking, and it worked: it answered, suggested an alternative and confirmed my order correctly. If it always worked like the second time, I'd happily use it. The face is a nice touch but not what matters to me.

### Simulation notes (out of character)
- **Persona traits that drove ratings and choices:** Aisha's focus on competence and clarity over charm, plus her conscientiousness. Her Form 2 ratings follow mostly from whether the order was understood: conversation 1 got low competence, ease and understanding scores (1 to 2), and conversation 2 got 4s and 5s. Friendliness and kindness stayed at 4 in both. I kept her ratings of the face fairly low because the persona isn't someone who studies the face. Her "calm, polite, efficient" style shaped what she said: short, complete, courteous sentences, and in conversation 2 she said explicitly that she wasn't ordering yet. That was a learning effect from conversation 1, so it's an order effect that confounds the comparison.
- **Confidence:** Moderately high that a real person like this would prefer conversation 2 and rate it as more competent. A real participant would likely be at least as annoyed by conversation 1. Some might have tried to correct the robot if the facilitator hadn't ended the session. Confidence is lower for the face items (q27–q29), because I only saw three still frames per turn, not a live animation.
- **Simulation vs. reality:** With text instead of voice there was no real mishearing, and I never heard the voice. Snapshots let me see "while it spoke" frames that a person watching live might catch or miss. Seeing them as discrete frames probably made the wink and blush in session 1 more noticeable than they would be in real time. On the other hand, a live viewer would see continuous motion and might notice expressions more in both sessions. The "while you waited" frames in both sessions showed happy, squinted arc eyes, which made the neutral condition look less neutral than I expected (this may be the idle or blink pose).
- **Buggy or surprising behaviour:**
  1. **Conversation 1 ended after a single participant turn on a false confirmation.** I only asked "do you have a matcha latte?" The robot answered "Matcha latte, coming right up with that earthy swirl — extra shot it is!", and the facilitator ended the session as if the order had been confirmed. The participant never placed the actual card order (large cappuccino, whole milk, extra shot), so the session 1 data reflect a robot failure plus an early stop, not a normal ordering interaction.
  2. **"Extra shot" appeared in the robot's reply although I never said it.** It is part of the order card, so either the robot's context or the end-of-conversation logic can somehow see the card, or it's a coincidental hallucination. Worth checking.
  3. **Harness timing:** in conversation 2, my first `say` command didn't return within 120 s and was moved to the background by the tool, even though the harness reported only a 6.5 s pause before the robot answered. The reply did arrive correctly in the end, and the second `say` (run with a longer timeout) returned normally.
  4. The robot never asked a confirmation question ("is that correct?") in either session; it only stated the order. The session ends as soon as the robot states an order, which gives participants no chance to correct it.

---

## P05: Lukas (agent model: sonnet)

Order: baseline (card A) → improved (card B)

### Notes after conversation 1

Yo that was quick. Asked for pumpkin spice, it said no (kinda garbled "pumpkin spice lot" lol) and tried to sell me caramel. Whatever, ordered my oat vanilla latte and it just got it, done in two lines. Pretty smooth honestly, bit boring tho. The wait before it answers was kinda long, like 6-7 secs, felt laggy. Face was cute, blinky eyes, they went big and round when it talked. Didn't really get my joke, no banter at all. Voice sounded like typical TTS robot lady.

### Notes after conversation 2

This one was funnier. Asked for matcha, robot heard "matches" and offered me an espresso, lol, glitch achieved. Still got my cappuccino order through no problem. The face did way more stuff this time, winked, stuck its tongue out, little blush marks, felt more alive and kinda cute. Still the 6-7 sec wait before it talks, bit annoying. Voice same TTS lady.

### Final form

- Preferred: **2**. The face did more stuff, winking and tongue out, so it was more fun and felt more alive.
- Noticed a difference: **yes**. In the second one the face had way more expressions (wink, tongue, blush). First one was mostly just round eyes and blinking.
- Comments: Wait before it answers is a bit long. Mishears stuff sometimes, but kinda funny.


### Debriefing interview (in character)
1. Yeah, the eyes got big and round when it talked, and it blinked/squinted when idle. In the second one it winked, stuck its tongue out and had little pink blush dots.
2. Conversation 2, I'm like 85% sure. Way more going on in the face.
3. Mostly yeah, the cute stuff fit the friendly vibe. The tongue out when it just confirmed a cappuccino was a bit random, but funny. Not really wrong though.
4. Kinda warmer and more alive, more fun to poke at. Not creepy at all.
5. The wait before replies (6-7 sec) and the mishearing (matcha to matches). The replies themselves were short and fine.
6. Cut the delay and make it joke back a bit, it ignored all my banter.

### Overall experience (in character)
Pretty chill. Ordering was easy both times, robot got my drinks right. It didn't really play along with jokes, but the face in the second round was cute and made it more entertaining. Laggy answer time was the main annoying thing.

### Simulation notes (out of character)
- Playfulness, extremes on forms and gut-feel rating drove my choices; I rated the second conversation higher on liveliness/likeability partly because the visible expressions stood out in the snapshots.
- Fairly confident a real person like this would answer similarly, though real ratings might be noisier and he might skip reading some items.
- Text instead of voice, no real mishearing, and static snapshots instead of a live face probably made expressions more salient and the delay less so.
- Technical: the second conversation's first `say` exceeded the 120 s tool timeout and ran in the background; it completed fine. Robot said "pumpkin spice lot" and "matches" (probably speech recognition or generation glitch). Nothing else buggy.

---

## P06: Mei (agent model: sonnet)

Order: improved (card A) → baseline (card B)

### Notes after conversation 1

Conversation 1 notes (Mei)

I was nervous. Robot said hello, I asked about pumpkin spice. It say no and suggest caramel, I don't want. Then it say "large" but I want medium, I say again. Then it say something about almond milk and extra shot, I don't understand why. I say oat milk again. At the end it said "oat milk latte is coming" but I am not sure it know medium and vanilla. A little confusing, maybe my English is not good, sorry.
The waiting before answer was long, I wasn't sure if it hear me. The face is cute, eyes change shape sometimes. Robot was polite, friendly.

### Notes after conversation 2

Conversation 2 notes (Mei)

This one was easier. I ask matcha, robot say no (it say "oops my bad", a little strange), then I order cappuccino and it repeat all correct. I felt less nervous. No big mistakes this time. Waiting is still long, like 7 seconds, I just wait quietly. Face is simple, eyes round, I think similar to before. Robot sound friendly.

### Final form

- Preferred: **2**. Second one was easier. The robot understand my order, no mistake.
- Noticed a difference: **yes**. In first one robot make some mistake, large and almond, I was confused. In second it was correct. Maybe face was a little different, I am not sure.
- Comments: The waiting is a little long. Robot is polite. Sorry for my English.


### Debriefing interview (in character)
1. The eyes and mouth changed shape sometimes, round eyes, small happy eyes. I thought it is cute. Not sure what it meant.
2. Maybe conversation 1? Because I remember the eyes changed more. But I am not very sure, maybe 60 percent. Sorry.
3. I did not think much about it. Mostly fine. When robot made mistake about large and almond, I didn't see it look sorry, I think.
4. A little friendlier maybe, but I was busy with my order and my English. Not creepy.
5. The replies and mistakes. In first one it was confusing. Also waiting before answer was long, I was not sure if it heard me.
6. Make the answer faster, and listen more carefully to my order (size and milk).

### Overall experience (in character)
I was nervous but the robot was polite and the face was cute. The first order had some mistakes and I had to repeat. The second was easy. I hope my English was okay, sorry.

### Simulation notes (out of character)
- Persona traits driving choices: weak English and shyness led to very short, apologetic turns, mid-scale ratings (3s), avoiding extremes; politeness led to positive-leaning "friendly/kind/nice" ratings.
- Confidence: moderate; real participant would likely also center on 3 and be influenced mostly by order accuracy rather than the face.
- Simulation differences: text instead of voice, no mishearing/accent issues, static snapshots instead of live face, so subtle expression dynamics were hard to perceive; I did not see strong expression differences between conversations (conv 1 looked more varied with eyebrows/blush, conv 2 mostly round eyes).
- Technical/surprising: one `say` call exceeded the 120 s tool timeout (robot shared/queued) and went to background; robot in conv 1 said "large" instead of medium and mentioned "tech fees"/almond milk nonsensically, and never explicitly confirmed vanilla. Also, I ran a pgrep to check the stuck process, which displayed other participants' commands in its output; I did not use that information.

---

## P07: Jonas (agent model: sonnet)

Order: baseline (card B) → improved (card A)

### Notes after conversation 1

Fairly pleasant, friendly little guy. Greeting was warm. The face was cute: dots, eyes that squint/blink, mouth that changes shape when it talks. It did seem to change expression a bit, though I didn't really read much into it.
Odd bits: the "no teeth to worry about" joke for the matcha question was a weird non-sequitur. Then it said "we don't serve gin" and offered a flat white when I'd said cappuccino, so it clearly misheard/mixed things up. Had to repeat myself. It got there in the end, but the "Oh wow" before confirming felt a bit off.
The wait of ~6-7 seconds before each answer felt long, you start wondering if it heard you. Didn't mind much, but a real barista would react faster.

### Notes after conversation 2

This time the face felt more alive: happy squinty eyes with little pink blush marks when it spoke, brows and eyes changing. Warmer and cuter than the first one, I think.
But the actual replies were messy. It said "medium-larty" and added an extra shot I never asked for, then after I corrected it, it started talking about "lighting" and "boped milk", which made no sense. Not sure the vanilla and oat milk got through properly, it sounded like it was reading garbled speech recognition back at me. Slightly confusing to end on.
Pumpkin spice answer was fine and polite. Waits of 7-9 seconds were noticeable again.

### Final form

- Preferred: **2**. The face felt friendlier and more alive in the second one, even though the replies were messier. Warmer overall.
- Noticed a difference: **yes**. In the second conversation the face showed more expressions, like happy squinty eyes and blush marks. In the first it mostly just blinked and changed the mouth. Second one also got my order more garbled.
- Comments: Replies were slow to arrive, and it mishearing words (gin, boped milk) was the most noticeable thing. Cute face though.


### Debriefing interview (in character)
1. Yes: the dot face blinked, squinted its eyes, and the mouth moved with the speech. In one conversation it had little happy arched eyes with pink blush marks, which I noticed straight away.
2. I think conversation 2 had the expressions, fairly sure (maybe 80%). The blush and happy eyes only showed up there.
3. Mostly it fitted, the happy look when greeting or confirming was fine. It was a bit odd that it looked cheerful while it was garbling my order ("boped milk"), so the happy face didn't match the confusion.
4. A bit warmer and more alive, yes. It softened the mistakes. Not creepy, rather cute, though I stay a bit sceptical about reading too much personality into dots.
5. The replies and mistakes shaped it most: mishearing, the random gin and teeth jokes, the extra shot I didn't order. Then the 7-9 second wait before every answer. The voice I can only imagine, it was fine.
6. Make it respond faster and confirm the order back clearly and correctly, with size and extras.

### Overall experience (in character)
Pleasant and interesting. The robot was friendly but unreliable with the actual order, and the long pauses made it feel less like talking to a barista. The expressive face made the second conversation feel nicer even though the content was worse.

### Simulation notes (out of character)
- Persona traits driving choices: observant about visual details and tone, calm and not easily irritated, so ratings of friendliness/likeability stayed moderately high while competence ratings were low due to mishearing.
- Confidence a real person like this would answer similarly: moderate to good; the noticing of the blush/happy eyes is plausible for a UX researcher, but I only saw three frames per turn, so I may have noticed expression differences more easily than a live participant would.
- Simulation differences: text instead of voice, so no speech-recognition errors on my side; the robot's garbled outputs ("gin", "boped milk") came from its side anyway. No real sense of timing, only the stated delay.
- Surprising robot behaviour: it answered "flat white" to a cappuccino, added an unrequested extra shot in conversation 2 (carry-over from conv 1 order?), and the final confirmation in conv 2 never restated the order cleanly. One `say` command exceeded the 120s tool timeout and was moved to background, but completed fine.

---

## P08: Karen (agent model: sonnet)

Order: improved (card B) → baseline (card A)

### Notes after conversation 1

Quick and easy, over before I knew it. The robot was friendly and said good morning back, which I liked. It seemed to think I asked about "matches" though, and said they only do coffee and cream, which made me smile. Didn't matter, I just ordered my cappuccino and it repeated it all correctly. The little face was sweet, the eyes changed and it had a bit of a blush. The pause before it answered was a little long, like Alexa having a think. Nice voice.

### Notes after conversation 2

Pleasant again, but this time it got my order a bit wrong. It said "black medium" and I had asked for a latte with oat milk and vanilla, so I hope they'd sort that out at the counter. It offered me a regular latte when they had no pumpkin spice, which was nice of it. The face seemed calmer this time, less little changes than the first time I think. Still polite and friendly, and still a bit of a wait before it answered.

### Final form

- Preferred: **1**. It got my order right and the little face seemed more lively and sweet, with a blush and everything.
- Noticed a difference: **yes**. In the first one the face moved more, I think, with little changes while it talked. In the second the face was calmer, and the robot mixed up my order.
- Comments: It was lovely and polite. A shorter wait before it answers would be nice.


### Debriefing interview (in character)
1. Yes, the eyes changed shape, and in the first one it had a little pink blush on its cheeks, which I thought was sweet. It also stuck its tongue out a little I think.
2. Conversation 1, I'd say. I'm fairly sure, maybe 80 percent. The second one looked calmer.
3. Mostly yes. It looked happy when it greeted me. I can't think of a moment where it felt wrong, though the tongue was a bit odd.
4. A little warmer, yes. It felt more alive, like a friendly person behind the counter. It wasn't creepy at all.
5. The polite replies, and the second time it got my order wrong (black medium instead of a latte with oat milk and vanilla). The waiting was a bit long too.
6. Make it answer a bit faster, and make sure it gets the order right.

### Overall experience (in character)
It was a pleasant little experience. The robot was polite and friendly, and I enjoyed it, a bit like talking to my Alexa but with a face. The face was charming. I'd be happy to order from it again, as long as it gets my coffee right.

### Simulation notes (out of character)
- Karen's agreeableness drove most ratings: high on friendliness, kindness, pleasantness, liking, even where the robot slipped (matcha heard as "matches", "black medium" in conv 2). I kept ratings mostly 3-5 and never went to 1.
- A real person like this would plausibly answer similarly, though real Karen might have objected out loud to the "black medium" mistake; the conversation ended right after so I could not.
- Text instead of voice, and image snapshots instead of live face, mean I saw only three frames per turn; I inferred expressiveness (blush, tongue, brows) from those. No mishearing from speech recognition occurred, but the robot did mis-hear/mis-parse "matcha" as "matches".
- Technical: the second `say` command timed out at 120 s in the foreground and moved to the background, but completed fine. Conv 1 face frames seemed more varied (blush, tongue); conv 2 looked almost neutral, with no pink details. Conv 1 robot ended the chat after one order reply; conv 2 reply said "black medium", an order error.

---

## P09: Omar (agent model: opus)

Order: baseline (card A) → improved (card B)

### Notes after conversation 1

# Notes, conversation 1 (P09)

- Quick. Asked about pumpkin spice, it said no and straight away offered a latte with vanilla, which was basically what I wanted anyway. Lucky guess or not, fine.
- Got the order right first time: medium, oat, vanilla. Repeated it back. That's what I'd want from a new barista.
- Didn't ask anything extra though. No hot/iced, no name, no "anything else". In a real shop you'd at least confirm size or ask for here or to go.
- The wait before it answers is long. 5-6 seconds of silence feels like forever across a counter.
- Face is simple, big round eyes and a smile. Eyes went to like happy squints at some points, I think. Didn't really watch it, was focused on the order.
- Friendly enough. Felt a bit like a vending machine with a nice voice.

### Notes after conversation 2

# Notes, conversation 2 (P09)

- Asked about matcha. It said "we only have espresso for matching"?? No idea what that means. Then suggested an espresso instead of a matcha latte, which is a weird swap.
- Ordered a large cappuccino, whole milk, extra shot. It read back "large espresso with whole milk and extra shot". That's wrong. A large espresso with milk isn't a thing, and it dropped the cappuccino. Then the session was ended before I could correct it. If a new hire did that I'd be on them.
- Face was busier this time. Happy ^^ eyes with little pink cheeks at the start, eyebrows at some point when it said sorry, and it winked with the tongue out when it confirmed the (wrong) order. Kind of cute, but a cheeky wink while messing up my drink is a bit much.
- Same long pause before every answer.
- Friendly, more alive looking, but I trusted it less.

### Final form

- Preferred: **1**. First one got my order exactly right and read it back correctly. Second one turned my large cappuccino into a 'large espresso with whole milk' and said something weird about matcha. For me getting the drink right is what matters.
- Noticed a difference: **yes**. The face moved a lot more in the second one: happy squinty eyes with pink cheeks, eyebrows, a wink with tongue out at the end. First one was mostly just round eyes and a smile. The second one also made mistakes in what it said, the first didn't.
- Comments: Pause before every answer is too long, around 5-6 seconds. It never asks follow-up stuff like hot or iced, here or to go, or 'anything else'. And it should catch obvious order mistakes. Would be fun to see if it could actually handle a busy rush.


### Debriefing interview (in character)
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

### Overall experience (in character)
Interesting from a work angle. It's friendly and quick to talk to, and the first order went fine, but it doesn't really know coffee. Offering espresso as a swap for matcha and turning a cappuccino into a "large espresso with milk" are things a trainee would get told off for. The face is cute and in the second round it felt more alive, but that doesn't matter much if the drink is wrong. My job is safe for now.

### Simulation notes (out of character)
- Traits that drove ratings and choices: Omar being a barista who is "very particular about coffee" and "judges baristas on whether they get the order right" drove the competence/intelligence ratings down hard in conversation 2 (2s), overriding the face being more lively there. The "mostly 3s and 4s, practical and fast" questionnaire style kept everything else in the middle. Being direct and not chatty kept turns short (two turns per conversation).
- Confidence: fairly confident a real person like this would prefer conversation 1 for the same reason (correct order vs. wrong order). The exact animacy/likeability numbers are softer; a real participant might rate the expressive condition higher on likeability than I did.
- Simulation differences: I saw three still frames per turn instead of a live animated face, which makes discrete expressions (wink, pink cheeks) easier to catch and remember than in a live session where you mostly listen. I also could not hear the voice or pause timing directly. The order error in conversation 2 was a confound that dominated my judgement; with voice, a real participant might also have misheard or been misheard more often. The idle/waiting frames in both conversations showed squinted arc eyes, which I read as blinking; a real viewer might have interpreted that differently.
- Buggy/surprising robot behaviour: in conversation 2 the robot said "we only have espresso for matching" (looks like "matcha" was turned into "matching", whether by ASR or the model), then confirmed "Large espresso with whole milk and extra shot" instead of a large cappuccino. The session was ended immediately on that wrong confirmation, so there was no chance to correct it. In conversation 1 the robot's unprompted alternative suggestion ("regular latte with vanilla syrup") happened to match the target order almost exactly, which was a surprising coincidence. Technically, the `say` command that ended conversation 1 exceeded the 120 s tool timeout and was moved to the background, although its output (robot reply plus end-of-conversation message) had already been printed; it later completed with exit code 0. No other harness problems.

---

## P10: Freja (agent model: opus)

Order: improved (card A) → baseline (card B)

### Notes after conversation 1

# Notes, conversation 1

- Got the order in without much trouble. It said "medium oat latte with vanilla syrup" back to me, so I think it understood. Then it said something like "your art team is brewing", which didn't really mean anything.
- No pumpkin spice, fine. It called it "larties" though, and pushed the latte as "our best choice". A bit salesy.
- I asked if it actually likes coffee. It said "oh we do love it", the machine "runs on passion". That's exactly what bothers me: it's a program and it claims to love things. And then it asked me what my thoughts were, as if we were having a chat. I didn't answer that.
- The face was cheerful pretty much all the time. Little pink cheeks while it talked, and at the end I think it winked and stuck its tongue out? Cute, but it felt put on, like it's designed to make me like it.
- Long pause before every answer, about 6-7 seconds. Felt like a long time just sitting there looking at the dots blink.
- Overall: polite and it worked, but it came across as fake-friendly. I'd rather just have a person.

### Notes after conversation 2

# Notes, conversation 2

- Shorter and simpler. I asked about matcha, it said no ("matcha larty" again, it seems to have a thing with that word) and offered an oat milk latte as "close by". That's not close to matcha at all, so it doesn't really know what it's talking about.
- Then I ordered the large cappuccino, whole milk, extra shot, and it repeated it back correctly and said it was on its way. Done. Easier than the first time.
- I didn't ask it anything personal this time, so no "we love coffee" stuff. That made it feel less fake to me, more like a machine just taking an order, which is honestly what it is.
- The face seemed calmer this time. Smiling, blinking, but I don't remember the pink cheeks or the wink. Or maybe I just paid less attention.
- Same long wait before every reply, maybe 7 seconds. You get used to it, but it isn't how a conversation works.

### Final form

- Preferred: **2**. It was more straightforward. It took my order and repeated it correctly and didn't try to be cute or act like it had feelings. In the first one it said it 'loves' coffee and runs on passion, and the face was winking and blushing, which felt staged to make me like it.
- Noticed a difference: **yes**. The face in the first conversation seemed more expressive: pink cheeks, a wink with the tongue out at the end. The second felt calmer, mostly just smiling. But I also asked it a personal question the first time, so maybe that's part of why it felt different.
- Comments: It mispronounced latte as 'larty' both times, and its suggestions were odd (oat milk latte instead of matcha?). The pauses before every answer were long. I'm not comfortable with a machine claiming it loves things. I'd prefer it just said it's a machine.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes, a bit. In the first conversation it had little pink cheeks while it talked and the eyes went into happy arches. At the very end it winked and showed a pink tongue. In the second one I mostly remember round eyes and a smile, nothing special. I wasn't watching it closely, I was trying to remember my order.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 1. I'm fairly sure, maybe 75%. The blushing and the wink stood out, and I don't remember anything like that in the second one.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   They fit in the sense that it was cheerful and so was the face. But the blushing came when I asked if it really likes coffee and it said "we do love it, it runs on passion". Blushing along with a claim to love something it can't love felt wrong to me. And the wink with the tongue at the end, after just repeating my order, was too much. It's a coffee order, not flirting.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)?**
   It made it a little more "alive" in a cartoon way, but mostly it made me more suspicious. If the face is chosen to look happy or shy, that's designed to make me warm to it. It doesn't feel anything, so the expression is a kind of performance. I trusted the plainer second conversation more.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   Mostly the replies. The "we love coffee" answer was the moment I decided it was fake. Then the small mistakes: "larty" instead of latte, the weird "your art team is brewing", and suggesting an oat latte as something close to matcha. The wait of about seven seconds before every answer also made it feel less like a conversation and more like using a machine.

6. **One thing you'd change about the robot.**
   Make it honest. If I ask whether it likes coffee, it should say it's a machine and doesn't taste anything. And drop the blushing and winking.

### Overall experience (in character)
It was fine, and I got both orders through without problems, which I suppose is the main thing. But I didn't enjoy talking to it. The first time it tried hard to be charming, with the passion talk and the winking face, and that's exactly the kind of thing that makes me uneasy about these systems, because it acts out feelings to make you like it. The second time was plainer and I preferred it, even though it was just as much a machine. I'd still rather order from a person in a small café.

### Simulation notes (out of character)
- **Traits that drove choices and ratings:** Freja's sensitivity to faked feelings and manipulation drove most of it. Her probing question ("do you actually like coffee?") got an answer about loving coffee and "passion", which pushed her conversation 1 ratings for Fake/Natural, Responsible and Like toward the low end. Her principled, low-end rating style kept almost all anthropomorphism items at 1–2 in both sessions. She preferred conversation 2 because it was plainer, not because it was better.
- **Confidence:** Moderately high that a real wary philosophy student would prefer the plainer session and rate the blush and wink as off-putting. Less sure about the exact numbers. One confound is real: I only asked the probing question in session 1, so the "fake feelings" reply and the expressive face landed in the same session. Some of the difference in her ratings comes from the reply, not the face.
- **Simulation vs. reality:** I read text instead of hearing a voice, so I couldn't judge whether "larty" was a TTS pronunciation spelling or a real wording error. A real listener might not notice it at all. Three snapshot frames per turn make the expressions more salient than a live glance would. My speech went through word-perfect, which removes the ASR errors a real participant might hit.
- **Buggy or surprising behaviour:**
  - The robot wrote "larties"/"larty" for latte in both sessions.
  - "Your art team is brewing!" is an odd, almost meaningless confirmation.
  - It suggested an oat milk latte as "close by" to a matcha latte.
  - It answered "do you actually like coffee?" by claiming to love it.
  - In session 1 it turned the question back on me ("What are your thoughts?").
  - Technical: the harness `say` call for my second turn in conversation 1 took over 120 s to return and hit the shell timeout. I had to wait for it in the background, even though the reply itself reportedly started about 7 s after I stopped talking. All other calls returned normally.
  - In session 2 (presumably the neutral one) the eyes and mouth still changed shape between frames (round eyes and an open mouth while speaking, arch eyes while waiting). As a participant, that's why I'm only about 75% sure which session was which.

---

## P11: Tomás (agent model: opus)

Order: baseline (card B) → improved (card A)

### Notes after conversation 1

# Notes conversation 1 (P11)

- Very short, too short. I only ask if they have matcha latte, first it hear "match" and say something strange about order counter. Then I say again matcha and it just... make an order for me?? Small matcha, oat milk, extra shot, caramel. I never order this. I wanted my cappuccino large, whole milk, extra shot, never get to say it.
- And then it's finished, "thank you that's the end". So I get a drink I don't want. In real café I would be a bit angry.
- Waiting ~6 seconds each time, feels long when you are in a hurry. Sigh.
- Face is friendly, smiling all the time, the eyes go round and then like happy squint. Ok, cute, but smiling while it gets my order completely wrong is a bit funny.
- Voice fine I think. Problem is it doesn't listen.

### Notes after conversation 2

# Notes conversation 2 (P11)

- Much better. Ask pumpkin spice, it says no we don't have, offer mocha instead. Ok, normal, like a real barista. I say no, medium latte oat milk, and I remember vanilla at the end, it got everything. Confirm, done. Fast, good, that's what I want.
- Still the ~6 second wait before each answer, still a bit annoying but only 3 turns so ok.
- The face this time did more things I think. Little pink cheeks, the eyes like ^ ^ happy, and at the end some wink with the tongue? Bit silly but fine, it fit with "coming right up". When it say "oh no" the eyes looked a bit sorry.
- This time it listened to me. That is the main difference for me honestly.

### Final form

- Preferred: **2**. In 2 it understood my order and was quick. In 1 it heard wrong and made an order I never asked, I never got to order my cappuccino.
- Noticed a difference: **yes**. First one it got everything wrong, second one correct. Also in the second the face did more, pink cheeks, wink, looked a bit sorry when it said they don't have pumpkin spice. First one was mostly just smiling.
- Comments: The wait before it answers is too long when you are in a hurry. And it should ask before it decides the order for you.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   A bit, yes. Not much, I was thinking about the order and my meeting. In the second one I saw the pink cheeks and the happy ^ ^ eyes, and at the end a wink with tongue out. In the first one it was just the smiling face, the eyes go round and then squint, I thought this is just how it looks normally, like blinking.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   2. Quite sure, maybe 80%. The first one was smiling also, so I am not 100%, but the cheeks and the wink were only in 2.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly ok. When it said "oh no, we don't make that" the eyes looked a bit sorry, that fits. The wink with the tongue for "coming right up" is a bit silly, a bit much for a coffee order, but not wrong. In the first one the face was smiling happy while it got my order totally wrong, that was a bit funny, but that was the "neutral" one I guess.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)?**
   A little warmer maybe, more alive. But honestly not more competent, competence is if it gets my order right. I liked the second more because it worked, the face is a small extra on top.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The mistake in the first one. It heard "match" instead of matcha, then it just invented an order for me, small matcha with oat milk, caramel, extra shot, and finished. I never said my cappuccino. That was the biggest thing. Also the waiting, around 6 seconds every time, when you are in a hurry this feels long.

6. **One thing you'd change about the robot.**
   Answer faster, and never confirm an order I didn't say. If it is not sure, ask me "you want to order the matcha latte?" before.

### Overall experience (in character)
Ok, quick and a bit funny. First conversation was a fail, it misunderstood and made up a drink I never asked, so I got nothing I wanted. Second one was smooth, three sentences and done, like a normal café. The face is cute, I noticed it more in the second, but for me the important thing is that it listens and is fast. The pauses are too long for someone who orders like me.

### Simulation notes (out of character)
- **Persona traits that drove ratings and choices:** hurried/impatient and "doesn't care as long as it works" dominated. Conversation 1's failure (misheard matcha, then hallucinated and confirmed an order I never placed) pushed competence/understanding/ease to the floor, and conversation 2's success pushed them up. Because the persona cares about function, the success/failure difference probably dominates over the expression manipulation in the Form 2 ratings; the anthropomorphism/animacy items in s1 were dragged down partly by halo from the failure. The "fill forms quickly, same answer in a row" trait shows in runs of 4s in s2 and repeated 2s/3s in s1. Ordering style (compressed, vanilla added as an afterthought) came from the persona's café description.
- **Confidence a real person would answer similarly:** moderately high for the direction (prefer 2, lower competence in 1). Lower confidence on the face items: a truly distracted real participant might not have noticed the blush/wink at all, and I saw them clearly in static snapshots.
- **Simulation differences:** snapshots present expressions as clearly labelled discrete frames, which makes them easier to notice than a live face you only glance at while listening. No real audio, so I couldn't judge the voice. ASR errors were simulated by the robot side ("match" for "matcha"), but I phrase things in clean text, so real mishearing would likely be more frequent with this accent. I didn't physically sit through the ~6 s pauses, only read about them.
- **Buggy/surprising behaviour:** in conversation 1 the robot, after my second sentence (just asking whether they have matcha latte), confirmed a full invented order ("Matcha latte, small, oat milk — extra shot and caramel syrup coming right up!") with details I never mentioned, and the session ended on that "confirmation". So I never got to order the card's large cappuccino with whole milk and extra shot; that conversation counts as a failed order. Its first reply ("Sorry about the match, but it's just our regular order counter...") was also incoherent. Conversation 2 had no problems.

---

## P12: Ingrid (agent model: opus)

Order: improved (card B) → baseline (card A)

### Notes after conversation 1

# Notes, conversation 1

What a funny little face! Just blue dots, but it looked so pleased with itself. It got little pink cheeks when it said hello, and at the end it winked at me and stuck its tongue out. I laughed out loud, my grandson would have liked that.

It had no matcha, but it offered me a green tea latte instead. I thought that was the same thing really, but never mind, I didn't want it anyway. Then I ordered my big cappuccino and it got it all right the first time. Very easy.

It was a bit quick and short with me. I told it about my grandson and it just went straight to the coffee. Well, a busy waiter, I suppose. And there is a little wait after you talk, you sit there and wonder if it heard you, but then it answers. The voice was clear enough.

### Notes after conversation 2

# Notes, conversation 2

No pumpkin spice latte either. They don't have any of the fancy ones here! But then it said "how about an oat milk latte?" and that was exactly what was on my card. I had to laugh, as if it had peeked. Clever little thing.

Again very quick and easy, two sentences and done. It said my latte with vanilla was on the way. I don't think it said "medium" back to me, but I suppose it heard me.

The face was nice and friendly, but a bit plainer this time I think. No wink and no pink cheeks that I remember, just the big round eyes and the mouth going. Maybe it was tired of me already! The little wait before it answers was the same as before, I am getting used to it.

### Final form

- Preferred: **1**. The first time it winked at me and had little pink cheeks, it made me laugh. It felt more cheerful and alive. Both were very easy and polite though.
- Noticed a difference: **yes**. In the first one the face did more, it winked and showed its tongue and blushed. The second one the face was more plain, just eyes and mouth. Also the second time it guessed my drink before I said it, that was funny.
- Comments: A very sweet robot, but it is in a hurry, it does not chat much. I told it about my grandson and it did not say anything about it. The little wait before it answers is a bit long, you wonder if it heard you. I think something like this could be nice in a care home for a bit of company, but it should talk a little more.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Oh yes, I noticed it straight away. The first time it got little pink cheeks when it said hello, like it was a bit shy, and at the very end it winked at me and put its tongue out. I laughed. When it said sorry about the matcha it looked a bit, how do you say, apologetic, with little eyebrows. The second time I thought the face was plainer, but I didn't think much about why. I thought maybe it was just tired of me.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   The first one. I am quite sure, because of the wink and the pink cheeks. The second one also had a smiling mouth and it blinked, so it was not dead, but nothing special happened.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly they fitted, yes. The sorry face when it had no matcha was right. The tongue out at the end was a bit cheeky for a waiter, my husband would have said "what manners!", but it was meant friendly, it said "coming right up" so I took it as a little joke. Nothing felt wrong.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   Warmer, and more alive. It felt like it was having fun with me. Not more clever, the coffee part was just as good both times. And not creepy at all, it is just little blue dots, it is more like a children's toy than a person.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   That it was so quick and short. I like to chat a little, I told it about my grandson and it just went on with the coffee. And the wait after I finished talking, six or seven seconds, I sat there thinking, did it hear me, should I say it again? Then the funny thing about the green tea latte, which I think is the same as matcha. And the second time it guessed my oat milk latte before I said it, that was lovely.

6. **One thing you'd change about the robot.**
   Let it chat a little bit more, say something back when you tell it something. A real barista would say "oh, how nice, with your grandson!" And answer a bit quicker.

### Overall experience (in character)
It was a lovely little thing to try on our day out. I was a bit nervous at first, I have never talked to a computer before, but it was much easier than I thought, you just talk to it like a young waiter and it understands you. Both coffees were ordered with no trouble. I liked the first time best, with the wink and the pink cheeks, it made me smile. I still think a real person is better for a chat, but in a care home something like this could cheer people up a bit, if it was a little more patient and talkative.

### Simulation notes (out of character)
- **Persona traits that drove ratings and choices:** "generous overall", "easily delighted" and "warm, chatty" drove nearly everything. Ratings sit at 3–5 with likeability/friendliness at the top. The persona's confusion with "Mechanical–Organic", "Inert", "Apathetic" and "Still–Surprised" led to guessed middle-ish values, and I rated "Calm–Agitated" as 2 (calm) because the robot seemed calm. Being chatty made me add small talk (grandson, "isn't it nearly the same thing"), which the robot ignored every time. That showed up in the notes and in Form 3 rather than in big rating drops. Conversation 1 scored a bit higher on the liveliness and face items because the wink and blush were memorable.
- **Confidence:** moderate. A real 63-year-old first-time user would probably be similarly generous and charmed. She might have been more thrown by the 6–7 s silence: with no voice interface experience she could easily have repeated herself or started talking again during the gap. She might also have noticed the face difference less, because in the live setting attention goes to listening to the voice.
- **Simulation vs. real:** I read every reply as clean text, so there was no mishearing and no listening effort with a synthetic voice. The persona's slow, old-fashioned English would probably cause some ASR errors in reality, and the long, rambling utterances would be riskier for speech recognition. I saw three labelled snapshots per turn instead of a live face. The labelled "while it spoke" frame makes expressions much easier to catch than they would be live, which likely inflates noticing of the condition difference, and the debrief guess here was easy. I also couldn't sit through the real wait.
- **Buggy or surprising robot behaviour:**
  - S1: it said "we don't serve matcha latte, but I can make a green tea latte". Matcha is a green tea latte, so the refusal and alternative don't really make sense.
  - S2: the alternative it offered for pumpkin spice was "an oat milk latte", which happened to be exactly the order on the card. That was a lucky coincidence, or the suggestion is biased.
  - S2: the final confirmation left out the size ("Your oat milk latte with vanilla syrup is on the way!", with no "medium"), but the conversation was still ended as confirmed.
  - The robot never acknowledged small talk. Replies were very terse (one sentence) and went straight to the order.
  - Latency was consistently about 6.5–7 s after the end of speech.
  - In the expressive session, the closing expression was a wink with the tongue out, which is a bit odd for a barista confirming an order. The idle face in both sessions alternated squinting/arc eyes with round eyes and a smile, so even the "neutral" condition is not fully static.
  - No technical errors from the harness.

---

## P13: Amara (agent model: sonnet)

Order: baseline (card A) → improved (card B)

### Notes after conversation 1

Quick and easy. Asked for pumpkin spice, it said no and suggested a plain latte, fair enough. Ordered my oat vanilla latte and it repeated it back right. Bit slow to answer, a few seconds of awkward silence, like a laggy Google Assistant. Face was cute, glowing dots, blinked and the mouth moved, but nothing much more than that. Voice was fine, a bit robotic. Does the job.

### Notes after conversation 2

Same deal, easy. No matcha, fine. This time the face did more, happy squinty eyes with little pink cheeks, even a wink with a tongue out at the end, which made me smile. Felt friendlier and more alive than the first time. Still waits a few seconds before answering, and the "we're about coffee, not art" line was a funny reply. Order repeated back correctly.

### Final form

- Preferred: **2**. The face was more expressive and felt friendlier, more alive.
- Noticed a difference: **yes**. In the second one the face showed more expressions, like happy eyes, pink cheeks and a wink. In the first it mostly just blinked and moved its mouth.
- Comments: Pretty good, order was right both times. The wait before it answers is a bit long.


### Debriefing interview (in character)
1. Yes, the glowing dots face. In the second chat it had happy squinty eyes, pink cheeks and a wink with the tongue out. In the first it mostly blinked and moved its mouth.
2. Conversation 2 had the expressions. Pretty sure, like 85 percent.
3. Mostly yes, it looked cheerful when it said the order was coming. The wink with the tongue at the end was a bit random, but cute rather than wrong.
4. A bit warmer and more alive, yes. It felt friendlier, less like a talking speaker. Didn't change how competent it seemed.
5. The replies being correct, and the wait of several seconds before it answered. The "coffee and treats, not art" line was funny. Voice was okay.
6. Make it answer faster.

### Overall experience (in character)
Easy and fun. Both orders came out right, no pumpkin spice or matcha, but fine. The second robot felt more charming. I would use it, if it were quicker.

### Simulation notes (out of character)
- Driven by: outgoing, direct, decisive persona; used extremes on friendliness items, high ease/understanding ratings, expecting good service and noting the delay.
- Confidence that a real person like this would answer similarly: moderate to good. Ratings of Fake/Natural and Conscious items are a guess.
- Simulation differences: text instead of voice, a handful of still frames instead of a live face, so expressions were easier to notice and compare than in real time. No speech recognition errors.
- Technical: the second `say` call exceeded the 120s tool timeout and moved to the background; it completed fine with the answer. The robot's answer about matcha was oddly worded ("not art") but acceptable.

---

## P14: Rasmus (agent model: sonnet)

Order: improved (card A) → baseline (card B)

### Notes after conversation 1

ok so it asked what i want. i asked about pumpkin spice and it said something weird about pumps and cups?? didnt really get it. then said no pumpkin. fine. ordered the latte and it got it in the end. took a while before it answered, kinda awkward waiting. face had eyes that changed a bit, ok i guess. a bit cringe talking to it but not terrible.

### Notes after conversation 2

it didnt get the matcha thing, offered a small oat latte which i didnt ask for. then said it didnt understand and asked flat white or cappuccino even though i said cappuccino. then at the end it said apple pie cappuccino with oat milk?? i said whole milk. whatever, it ended so i didnt bother correcting. kinda annoying. face mostly just eyes, didnt notice much.

### Final form

- Preferred: **1**. it got my order right in the first one. second one got it wrong.
- Noticed a difference: **yes**. the first one had more face stuff i think, like the eyes moved more. second one it got my order wrong.
- Comments: -


### Debriefing interview (in character)
1. Yeah, the eyes changed shape and there were some pink dots on the cheeks once. Mouth moved when it talked.
2. Conversation 1, I guess. Maybe 65% sure. Second one was mostly just round eyes.
3. Mostly fine I think. Didn't really think about it. Not sure it matched when it got my order wrong, it just looked the same.
4. Not really. Nothing much. Maybe a tiny bit more alive in the first one.
5. The replies. It said weird stuff about pumps and apple pie. And the waiting before it answered, that was awkward.
6. Make it understand the order, and answer faster.

### Overall experience (in character)
It was ok. A bit cringe talking to a laptop but not bad. First time it got the order, second time it messed up and I just let it go. The wait before replies was the most noticeable thing.

### Simulation notes (out of character)
- Traits driving choices: brevity, low effort, indifference, middle-of-the-road ratings; mild irritation at errors lowered conv 2 scores.
- Confidence: fairly high that a real person like this would give terse input and mostly 3s; Form 3 preference driven by order accuracy rather than the face.
- Simulation differences: text instead of speech (no mishearing), snapshots instead of live face, so expression noticing was based on 3 frames per turn. Cheek blush and brow shapes were noticeable in conv 1 snapshots; conv 2 I judged as mostly neutral/round eyes.
- Robot behaviour: conv 1 odd reply to pumpkin spice ("pumps or cups"); conv 2 offered unrequested small oat latte, claimed not to understand a clear order, and finally confirmed "apple pie cappuccino with oat milk" (wrong). One `say` took over 120s to return (backgrounded), no data lost.

---

## P15: Elena (agent model: sonnet)

Order: baseline (card B) → improved (card A)

### Notes after conversation 1

Notes after conversation 1 (Elena)

I asked about matcha latte two times. First time robot said about lattes with oat milk and vanilla, I think it did not hear me well. Second time it said no matcha. This was a little confusing, I had to repeat. Then my order it repeated correctly: large cappuccino, whole milk, extra shot. This was good, I was happy it said the full order back.

The waiting was long, maybe 7-8 seconds, I was not sure if it heard me. The voice was clear but of course like a machine. The face with the dots was friendly, a smile, the eyes changing a bit. A little strange but okay. I was nervous but it was not so bad.

### Notes after conversation 2

Notes after conversation 2 (Elena)

I asked for pumpkin spice latte. Robot said something like "pumpkin spice lye", it did not understand well, and offered hot chocolate, which I did not ask. Then I ordered medium latte with oat milk and vanilla syrup. The robot said only "medium latte, oat milk" - I did not hear vanilla syrup. I am not sure it has the vanilla, I wanted to check but the conversation ended. This worries me a little.

The face this time moved more, I saw small pink cheeks and eyebrows going up, some different shapes. It looked more alive maybe, more friendly. Waiting again long, around 6-7 seconds. Voice same as before.

### Final form

- Preferred: **none**. In both I got my coffee but the robot did not understand me well the first time in both. In the first it repeated my full order, in the second the face was nicer. So I cannot say one is better.
- Noticed a difference: **yes**. In the second conversation the face moved more, it had pink cheeks and eyebrows moving. In the first the face was more simple. Also in the second the robot did not say vanilla syrup when it repeated my order.
- Comments: The waiting before it answers is long. It would be good if it repeats the whole order so I can check it.


### Debriefing interview (in character)
1. Yes, a little. The face is made from dots, it smiles and the eyes change shape. In one conversation I saw small pink cheeks and eyebrows going up.
2. I think conversation 2, because of the pink cheeks and the more different shapes. I am maybe 70 percent sure. In the first the face looked more simple.
3. Mostly it was okay, I did not pay so much attention, I was listening and thinking about my order. When it said sorry about the pumpkin spice, the face with the eyebrows up looked a bit like surprised, I think it fits. I cannot say something was really wrong.
4. A little warmer maybe, more alive. But I am still a bit careful with robots, so not so much. The face does not change that the robot did not understand me well.
5. The replies and mistakes were more important: it said "lye" for latte, offered things I did not ask, and in the second it did not say vanilla. Also the waiting is long, 6-8 seconds, I was not sure it heard me.
6. I would make it answer faster, and repeat the complete order every time so I can check it.

### Overall experience (in character)
I was nervous before, but it was not difficult. The robot is polite and the face is friendly. It made some mistakes with what I said, so I had to repeat and check carefully. In the end I think I got what I wanted, but the second order I am not sure about the vanilla syrup.

### Simulation notes (out of character)
- Persona traits that drove choices: carefulness (repeating questions, noticing the omitted vanilla), anxiety and caution towards technology (middling, slightly low ratings, low Godspeed-type human-likeness scores), limited English comfort (simple phrasing).
- Confidence a real person like this would answer similarly: moderate to good; ratings stayed near the midpoint with a slight negative lean, as a cautious participant would.
- Simulation differences: text instead of speech, so no mishearing or accent issues; I saw only three snapshots per turn, so I noticed face differences (pink cheeks, raised brows) more than a real person listening while talking probably would. No real sense of waiting beyond the reported seconds.
- Surprising robot behaviour: it ignored or misheard the matcha question in conv 1 (offered oat milk latte, then said no matcha), misheard "latte" as "lye" in conv 2 and offered unrequested hot chocolate, and in conv 2 confirmed the order without vanilla syrup, yet the conversation ended. The first `say` in conv 1 turn 3 hit the 120s tool timeout and moved to background, but completed fine.

---

## P16: Pieter (agent model: sonnet)

Order: improved (card B) → baseline (card A)

### Notes after conversation 1

Quick and easy. No matcha, fine, he just said no and I ordered my cappuccino, done. The weird bit: it offered caramel syrup when I asked for matcha, which makes no sense, but whatever. Wait before it answered was a bit long, like 7 seconds, I said "hello?" in my head. Face was moving a lot, eyes changing shape, a little tongue thing at the end, kinda cute / gimmicky. Voice fine. Got my order right, that's what matters.

### Notes after conversation 2

Annoying one. Asked for pumpkin spice, no problem, but then it kept pushing caramel on me, three times, I said vanilla and it still said caramel. Then something about coconut and "oatmeal quickener", what? Got there in the end, vanilla oat latte, but it took way too many rounds plus that 7 second wait every time. Face was kinda flat this time, just big round eyes, didn't do much. Friendly voice though, I'll give it that.

### Final form

- Preferred: **1**. First one was quick and it got my order right straight away. Second one it kept saying caramel when I said vanilla.
- Noticed a difference: **yes**. First time the face did more stuff, eyebrows, a wink, a tongue. Second time it was mostly just round eyes. Second order was also way more messy.
- Comments: Wait is too long, 7 seconds, I'm hungry. Stop suggesting caramel.


### Debriefing interview (in character)
1. Yeah, the eyes changed shape, brows going up, a wink-ish thing, some pink cheeks and a little tongue at the end of the first one. Second time it was mostly big round eyes.
2. Conversation 1 for sure, the one with all the faces. Like 80% sure.
3. Mostly it didn't really fit or I didn't think about it. The tongue sticking out when it said my order was on the way was funny, okay, not wrong. Nothing felt terrible, I wasn't really watching closely, I was hungry.
4. A bit more alive in the first one, kind of cute. But it's a gimmick, it doesn't make the coffee faster. Didn't really change how I felt.
5. The replies and the waiting. Seven seconds every time is long. And the caramel thing in the second one, it kept ignoring that I said vanilla. That annoyed me way more than the face.
6. Cut the wait, and make it actually listen to what I order.

### Overall experience (in character)
First order was quick and fine, second was a hassle because of the caramel and coconut nonsense. Robot was friendly enough, but it's too slow and the face is a nice extra at best. If it was faster and got orders right I'd use it, I just want my coffee.

### Simulation notes (out of character)
- Pieter's impatience and gimmick-scepticism drove ratings: high on ease/understanding in conv 1, low on competence/intelligence in conv 2 because the robot repeatedly substituted caramel for vanilla and mentioned coconut and "oatmeal quickener". Face ratings followed what the screenshots showed (varied expressions in conv 1, neutral round eyes in conv 2).
- Fairly confident a real blunt, impatient person would respond like this; extreme ratings were moderated a little.
- Simulation differences: text instead of voice, a few snapshot frames instead of a continuous face, no mishearing by speech recognition, so real participants might see more misunderstandings and attend to the face less.
- Robot oddities: in both conversations it offered caramel syrup unprompted (even as a "matcha" substitute), hallucinated "coconut isn't an extra" and "oatmeal quickener" when no such request was made, and needed a second turn to confirm in conv 2. Reply latency was a consistent 6-7.5 s.

---
