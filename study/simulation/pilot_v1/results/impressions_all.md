# Simulated participants: notes, free-text answers and debriefing

LLM agents playing personas, not human participants. Everything below was written in character, except the *Simulation notes* sections.

## P01: Mikkel

Order: baseline (card A) → improved (card B)

### Notes after conversation 1

# Notes: conversation 1

- Short and to the point. Three turns, order confirmed correctly on first try. Good.
- No pumpkin spice. Fine. Suggested a mocha instead, which is a strange alternative. Pumpkin spice and mocha have not much in common. Felt like a random menu item.
- "Oops" is a bit of a fake human touch. Not needed.
- ~6 s wait before every answer. That is long. In a real café queue that would get annoying fast. Probably silence detection plus LLM latency.
- Face: cyan LED dot matrix, two round eyes, mouth. Mouth moved while talking, at one point it looked like a smile/grin shape. Eyes did not really change. Hard to say if that was an expression or just lip sync.
- Overall: works, does the job, nothing impressive. Did not try to test it much this time.

### Notes after conversation 2

# Notes: conversation 2

- Face was clearly different this time. Greeting: happy ^ ^ eyes with pink cheeks. Then raised eyebrows when it said matcha is not on the menu. At the end a wink with a pink tongue sticking out. Very emoji.
- Greeting smile was fine. Eyebrows sort of fit the "sorry, we don't have it". The wink with tongue on "coming up" was too much. Gimmick.
- Content was weaker. No matcha, but it offers a "green tea latte that's close". Matcha latte IS a green tea latte. Asked what the difference is, and it said matcha is ground into a paste. It is a powder. Classic LLM confidently making something up.
- Order itself was confirmed correctly, first try.
- Waits felt longer this time, 7-8 s. Annoying.
- Overall: more animated, friendlier looking, but did not make it smarter. If anything the cute face plus the wrong fact made it feel more like a toy.

### Final form

- Preferred: **1**. It was faster and it did not say anything wrong. Asked, ordered, confirmed. In the second one it offered a green tea latte as an alternative to matcha, which is basically the same thing, and then claimed matcha is a paste. I want a barista that gets the order right, not one that makes things up.
- Noticed a difference: **yes**. In the second conversation the face showed expressions: happy eyes with pink cheeks at the greeting, raised eyebrows when it said they had no matcha, and a wink with the tongue out at the end. In the first one only the mouth moved while it talked. The second also had slightly longer waits and the factual mistake.
- Comments: The 6-8 second pause before every answer is too long for a café. The expressions are a nice touch but they don't fix wrong answers. The wink with tongue felt a bit silly.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes. In the second conversation it was obvious: happy curved eyes with pink cheeks at the greeting, raised eyebrows when it said there was no matcha, and a wink with a pink tongue at the end. In the first one the eyes were just two round blobs and only the mouth moved. I did think the mouth looked a bit like a grin in the first one, but that was probably just the lip sync.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 2. Very sure, close to 100%. The pink pixels and the wink are hard to miss.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Partly. The smile at "Hi, what can I make you" is fine. The raised eyebrows on "matcha isn't on our menu" kind of fit, a bit sorry or surprised. The wink with tongue out when confirming a cappuccino did not fit. Nothing about "large cappuccino, extra shot" is cheeky. It looked like it picked a random fun emoji. Also it was showing a neutral face while explaining the paste thing, which is the moment where it was actually wrong, so the face does not know when the content is bad.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   A bit warmer and livelier, yes, I will admit that. Not more competent. If anything the cute face combined with a made-up fact made it feel more like a toy. Not creepy, it is too cartoonish for that.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The replies and the mistakes. The matcha / green tea latte thing and "paste" told me more about the system than the face did. Then the waiting: 6 to 8 seconds every time is long, you notice it every turn.

6. **One thing you'd change about the robot.**
   Cut the response delay. Shorter end-of-speech detection, faster model, or at least start talking sooner. And give it a fixed menu it actually checks, so it does not invent alternatives or facts.

### Overall experience (in character)
It worked. Both orders were understood and confirmed correctly the first time, which is more than I can say for Siri. But it is what I expected: an LLM with a face on top. The expressions in the second round made it look friendlier and more alive, I noticed them immediately, but they did not change what it can do, and the wink was cheesy. The thing I would care about as a customer is speed and correctness, and there it was okay but slow, and it made up one small fact. Nice student project, though. The LED dot face looks good.

### Simulation notes (out of character)
- **Traits that drove ratings and choices:** scepticism toward "fake" social robots and focus on efficiency/correctness drove most of it. That is why conversation 1 was preferred despite conversation 2 being visibly more expressive, and why conversation 2 got lower ratings on Natural, Knowledgeable, Intelligent and Sensible (the matcha/"paste" error) while getting higher ratings on Lively, Humanlike, Lifelike, Friendly and the expression items. The "test it a little" trait led me to challenge the green tea latte suggestion, and that is what exposed the factual error. In conversation 1 I asked nothing extra, so the two conversations were not equally demanding. That confounds the comparison somewhat.
- **Confidence:** moderately confident. A sceptical robotics student would very likely notice the expression manipulation immediately (the blush and wink are salient) and would likely discount it. Whether he would penalise the Natural rating for the expressive condition or reward it is less certain; some would rate it higher. Preferring conversation 1 depended mainly on the factual error, which comes from my own follow-up question and not from the condition.
- **Simulation differences:** with text instead of voice there were no ASR errors, so both orders went through perfectly, which a real participant may not get. I saw one static snapshot per reply instead of continuous animation, so I could not judge transitions, timing of expression onset, blinking, or whether the mouth sync looked natural. The delays were only stated as numbers, so I imagined them and did not experience them. The neutral condition's mouth shapes in snapshots (s1_r02, s1_r03) looked somewhat like a smile/grin, which may make the neutral condition look less neutral than intended.
- **Buggy or surprising behaviour:** the robot offered a "green tea latte" as an alternative to a matcha latte, then said matcha is "ground into a paste" (it is a powder). In conversation 1 it offered a mocha as an alternative to pumpkin spice, which is an odd pairing. In s2_r03, the reply where it gave the wrong fact, the face was neutral (round eyes), while the other s2 replies had expressions; maybe deliberate, maybe the model chose neutral. The wink plus tongue on a plain order confirmation seemed mismatched to the content. Response latency went from about 6 s in conversation 1 to 7-8 s in conversation 2. That may just be longer replies, but it is a possible confound if the expression generation adds latency.

---

## P02: Sofia

Order: improved (card A) → baseline (card B)

### Notes after conversation 1

# Notes, conversation 1 (Sofia)

- So cute!! The face made of little blue lights, with pink cheeks at the start, like it was blushing or smiling at me. I liked it immediately.
- I asked for the pumpkin spice latte and it said no, they don't have, and the eyes looked a bit sad, like sorry. Then it proposed a mocha, which is nice, like a real barista that tries to help you.
- At the end when it confirmed my latte it did a little wink, I think, with the pink tongue? Very funny, I laughed.
- It was fast to order, it understood everything at the first time: medium, oat milk, vanilla. Perfect.
- A bit strange: the waiting before it answers, like 6 seconds. I didn't know if it heard me. In a real café it would be a bit awkward.
- It did not say anything when I told it is cute :( a real barista would say thank you! But ok, it is a robot.
- Very short conversation, I wanted to chat a little more ahah.

### Notes after conversation 2

# Notes, conversation 2 (Sofia)

- Mamma mia, this one was very fast and very confused ahah. I only ASKED if they have matcha latte, and the robot already said "matcha latte coming right up"! I didn't even order yet, I wanted a large cappuccino with whole milk and extra shot.
- And it said "extra shot, on the house"... but I never said extra shot? Strange, maybe it just likes extra shots. It was kind of it to give it free, but it's on the wrong drink.
- Then the facilitator said it was finished, so I got a drink I didn't really order. A bit frustrating, I didn't have the chance to correct it.
- The face this time was more... normal? Just two round eyes and the mouth moving. No pink cheeks, no wink. It looked a bit more like a machine, less cute than before.
- The waiting was the same, around 6 seconds, again a little awkward.
- Still friendly voice and "on the house" is sweet, so I'm not angry, but it didn't really listen to me this time.

### Final form

- Preferred: **1**. In the first one the robot understood my order perfectly and it was so cute, with the pink cheeks and the little wink at the end, and it looked a bit sorry when it didn't have the pumpkin spice. In the second one it gave me a matcha when I only asked if they have it, so I couldn't order my cappuccino.
- Noticed a difference: **yes**. The face! In the first conversation the face changed a lot: happy eyes with pink cheeks, sad eyebrows, a wink with the tongue. In the second it was just round eyes and the mouth, more like a machine. Also the second time it didn't understand me and finished too quickly.
- Comments: I really liked it, it's very cute. Maybe it should wait a bit less before answering, and it should ask 'do you want to order this?' before making the drink. Also it could say thank you when you give it a compliment!


### Debriefing interview (in character)

1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes, I did! In the first conversation it had pink cheeks at the start, like blushing, and happy curved eyes. When it said there was no pumpkin spice the eyebrows went a bit sad. At the end it made a wink with a little pink tongue, I laughed. In the second one it was just two round eyes and the mouth that moved, so I already wrote in the form that the face was different.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   The first one, I'm very sure, like 95%. The second face was really just round circles.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly yes. The sad eyebrows with "we don't have pumpkin spice" was perfect, like a barista saying "sorry". The happy face at hello also fit. The wink with the tongue when it confirmed my latte was a little bit random maybe, a bit cheeky for "your latte is coming", but I found it funny, not wrong.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   Warmer and more alive, for sure. With the expressions it felt like it had a personality, like it cared a little. The neutral one felt more like a machine, like a vending machine that talks. Not creepy at all, the dots are too cute for creepy. Maybe a bit more competent too, but honestly that was more because the first time it understood me and the second time it didn't.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The mistake in the second conversation: I only asked if they have matcha and it already made it, with an extra shot that I didn't ask for, and then it was finished. I couldn't even say my real order. Also the waiting of six seconds every time, I was never sure if it heard me. The replies were short but friendly, I liked "on the house" even if it was the wrong drink.

6. **One thing you'd change about the robot.**
   It should check before making the drink, like "so you want a matcha latte?", instead of deciding alone. And answer a bit faster. And say thank you when I say it's cute!

### Overall experience (in character)

It was really fun, it was my first time talking to a robot and it was cuter than I expected. The first conversation was like a real café, it understood everything and the little face with the cheeks and the wink made me smile. The second one was a bit of a disaster ahah, it was friendly but it didn't listen and gave me a drink I didn't order, and the face was more boring. I'd still like to talk to it again, maybe with a bit more chatting, it answers very short.

### Simulation notes (out of character)

- **Traits driving ratings:** Sofia's warmth, politeness and "benefit of the doubt" kept likeability/friendliness high in both sessions (5s in S1, 4s in S2 even after the error). Her enthusiasm about robots and expressiveness made the visible expressions in S1 salient and pushed the animacy/anthropomorphism items up there. The competence and "understood me" items in S2 were driven mostly by the wrong-drink error rather than by the face, so S2's lower scores are a confound of condition and task failure.
- **Confidence:** Fairly confident a real warm, robot-enthusiastic participant would prefer S1 and notice the face difference, since the S1 expressions (blush, sad brows, wink with tongue) are quite visible even in still snapshots. Less sure about exact magnitudes; a real person might be harsher on competence in S2, or more forgiving given "on the house".
- **Simulation vs. real:** I saw only one still snapshot per reply, not the animation, so I couldn't judge "moving rigidly/elegantly" or transitions; I rated those from vague impressions. No audio, so voice quality and the 6.5 s latency were only imagined. Text input means no ASR errors from my Italian accent, which a real Sofia might have triggered. Both conversations were very short (2 turns and 1 turn), so there was little material to rate on.
- **Bugs / surprising behaviour:** In S2 the robot treated a yes/no availability question ("do you have matcha latte?") as an order and immediately "confirmed" it, so the facilitator ended the session after one turn and I never got to order the card's large cappuccino. More surprising: it added "extra shot ... on the house", although I never said "extra shot". That detail is on the S2 order card, so it may be a coincidence (common upsell) or could indicate the card/target order leaking into the robot's prompt; worth checking. In S1 the robot also ignored the "you are so cute" compliment, and it never confirmed size in S2. Response latency was a constant ~6.5 s on every turn.

---

## P03: Henrik

Order: baseline (card B) → improved (card A)

### Notes after conversation 1

# Notes, conversation 1 (P03)

- Fast. Good. Two questions and I had my order. That is how it should be.
- I asked for matcha, it said no and then offered me mocha. Matcha, mocha. Did it hear me wrong, or is it a joke? Anyway I did not want it.
- It got the cappuccino right. Large, whole milk, extra shot. No mistakes.
- The waiting is long. Six seconds each time. You sit there and look at it and wonder if it heard you. A person would just nod.
- The face is blue dots. Two eyes and a mouth. The mouth moves when it talks, maybe it smiled a little. Otherwise I did not see much. It looks like a toy.
- The voice is OK, a bit too cheerful. "Coming right up!" Fine. But I still do not get a coffee from it.

### Notes after conversation 2

# Notes, conversation 2 (P03)

- Again quick. Pumpkin spice, no. Then my latte. Medium, oat milk, vanilla. Correct.
- It said caramel is "close" to pumpkin. It is not. Same as last time with the mocha. It always wants to sell me something else.
- The face was different this time. Happy eyes like little roofs, and pink cheeks when it said hello. Eyebrows went up when it said they had no pumpkin. At the end it winked at me and put out a pink tongue. A bit much. I am 58, I do not need a coffee machine to wink at me.
- But I must say, it looked more awake than the first time. Less like a screen saver.
- Still the long pause before it answers. Six seconds. Every time.

### Final form

- Preferred: **none**. Both were quick and got my order right. That is what matters. The second one made more faces, it looked a bit more awake, but the wink with the tongue was too much for me.
- Noticed a difference: **yes**. In the second one the face moved more. Happy eyes, pink cheeks, eyebrows up, and a wink at the end. The first one was mostly just round eyes and the mouth moving.
- Comments: The pause before it answers is too long. And it should not try to sell me something else when they do not have what I ask for. Mocha is not matcha, caramel is not pumpkin.


### Debriefing interview (in character)

1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes. The second time it made faces. Happy eyes like small roofs, pink cheeks, the eyebrows went up, and at the end a wink with a pink tongue. The first time it was just two round eyes and a mouth that moved. I wrote it on the form already.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Number 2. Very sure. The first one did almost nothing.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly yes. Happy when it says hello, eyebrows up when it says sorry, no pumpkin. That fits. The wink with the tongue at the end, no. I order a latte, I am not on a date. That was out of place for me.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   A little more alive, I give it that. It looked like it was paying attention. More competent, no, it made the same coffee as the first time. Warmer, not really. I know it is a program. A smile on a screen does not make it my friend.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The waiting. Six seconds every time, you sit there like a fool. And the replies. It was correct, I will say that, it got both orders right. But mocha instead of matcha, caramel instead of pumpkin. It tries to sell. I do not like that.

6. **One thing you'd change about the robot.**
   Make it answer faster. And if you do not have it, just say no.

### Overall experience (in character)

It was fine. Shorter than I thought, which is good, I was on my break. The robot understood me both times and repeated the order right, so for ordering a coffee it works. But I would still rather have a person behind the counter. The faces in the second one made it a bit more lively, but they do not change much for me. It is a coffee. I want it quick and correct, and the long pause is the worst part.

### Simulation notes (out of character)

- **Persona traits that drove ratings and choices:** Henrik's scepticism toward robots/AI and his "not easily charmed" personality kept the anthropomorphism and likeability ratings low-to-mid in both sessions (mostly 1–3). His practical, time-focused attitude made task success (correct order, fast exchange) the main driver of competence and ease ratings (4s in both). I gave session 2 small bumps on liveliness/animacy items (lively, alive, moving elegantly, lifelike) and on the expression-perception items (q27, q29), but kept likeability flat and lowered "sensible" slightly because of the tongue-out wink, which I judged a reserved 58-year-old would find silly. Form 3 preference "none" reflects that he cares about the coffee, not the face.
- **Confidence:** Moderately confident. A real sceptic like this might either ignore the face entirely (rating both sessions near-identically) or react more negatively to the playful expressions; my choice of a slight animacy increase with no likeability increase is a middle path. The NARS answers (Form 1) feel quite plausible for this persona.
- **Simulation vs. real participant differences:** I saw static snapshots, one per reply, so I could study each face more deliberately than someone glancing at a live, moving face. That likely made the expression difference in session 2 easier to notice than it would be live. In session 1 I could not tell idle-blink/talking mouth movement from expression, which a live viewer might have perceived differently. No mishearing happened (text input), so the robot's speech recognition was never really tested; the Danish accent and hesitations of a real Henrik might have caused errors. The ~6 s latency was only described, not experienced, so its annoyance is imagined.
- **Buggy or surprising behaviour:** The robot suggested a "mocha" in response to "matcha" in session 1, which reads like a sound-alike substitution (or a deliberate near-match upsell); in session 2 it called caramel "close" to pumpkin spice. Both alternatives were offered unprompted. The session 2 closing face (one eye winking, pink tongue out) seemed an unusual choice for an order confirmation. Response latency was consistently 6–6.5 s. No technical failures with the harness.

---

## P04: Aisha

Order: improved (card B) → baseline (card A)

### Notes after conversation 1

# Notes, conversation 1

- Quick and painless. It got the full order (large cappuccino, whole milk, extra shot) right on the first try and repeated it back, which is exactly what I want.
- Suggesting an oat milk latte as a replacement for matcha was a bit random. Not really the same kind of drink, but at least it answered the question clearly.
- The pause before each answer was around 6-7 seconds. Noticeable, I was starting to wonder if it heard me. Fine for a prototype, slow for a real café.
- The face did change: happy eyes and little pink cheeks at the greeting, a sort of apologetic look with slanted brows when it said no matcha, and then a wink with the tongue out when it confirmed. The wink was a bit much for confirming a coffee order, but it fit the cheerful tone.
- Overall friendly and competent. Didn't need to repeat myself, which is the main thing.

### Notes after conversation 2

# Notes, conversation 2

- Just as efficient as the first one. Medium latte, oat milk, vanilla syrup, repeated back correctly. No problems.
- "Mocha is our closest match" to a pumpkin spice latte? Not really. Same pattern as last time: it says no clearly and then suggests something that doesn't quite fit. Harmless though.
- Same 6-7 second wait before every answer. Still a little long.
- The face was much plainer this time. Round eyes the whole time, only the mouth moved when it talked. No cheeks, no wink, nothing when it said no. Felt a bit more like a machine reading out a confirmation. Honestly that didn't bother me much, it did the job.

### Final form

- Preferred: **1**. Only a slight preference. Both got my order right first time and were equally quick (or equally slow). In the first one the face reacted to what it was saying, so it felt a bit warmer and more engaged. The second was fine, just flatter.
- Noticed a difference: **yes**. In the first conversation the face had expressions: happy eyes with pink cheeks at the start, an apologetic look when it said they had no matcha, and a wink when it confirmed. In the second the eyes stayed the same round shape and only the mouth moved. The replies themselves were very similar in both.
- Comments: Works well for a simple order. The 6-7 second pause before each reply is the main thing I'd improve. Also its suggested alternatives (oat milk latte for matcha, mocha for pumpkin spice) didn't really make sense; it would be better to just say no or suggest something actually similar.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes. In the first conversation the eyes changed shape: happy curved eyes with little pink cheeks at the greeting, slanted brows that looked a bit apologetic when it said no matcha, and a wink with its tongue out at the end. In the second one the eyes stayed as round blobs and only the mouth moved.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 1. Very sure. The difference was obvious once I thought about it.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly. The happy greeting and the sorry look for "we don't have matcha" fit well. The wink with the tongue out while confirming my cappuccino was a bit over the top. Not wrong exactly, just more playful than the moment needed.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)?**
   A bit warmer and more alive, yes. It felt like it was reacting to me rather than just reading text. It didn't make it seem more competent though; both took my order equally well, and that's what I care about most. Not creepy at all.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   That it got the order right first time both times and repeated it back. The 6-7 second wait before every reply was the main negative. And the odd alternative suggestions (oat milk latte instead of matcha, mocha as the "closest match" to pumpkin spice) made it seem a bit less knowledgeable.

6. **One thing you'd change about the robot.**
   Cut down the response delay. A couple of seconds would make it feel much more natural.

### Overall experience (in character)
Pleasant and quick, which suited me since I had to get back to the lab. The robot understood my full order in one go both times and confirmed it clearly, so I never had to repeat myself. The expressive face in the first conversation made it feel friendlier, but honestly I'd have been happy with either version as long as it works. The waiting and the slightly random suggestions were the only things that stood out as unpolished.

### Simulation notes (out of character)
- **Traits that drove ratings and choices:** Aisha's focus on competence and clarity over charm. Both sessions were functionally identical and flawless, so competence and usability ratings stayed the same across sessions (q19-q23, q30, q31). The face condition only moved the anthropomorphism/animacy items (q4, q6, q8, q9, q11) and the manipulation-check items (q27-q29) by about one point. Her Form 3 preference for conversation 1 is deliberately marked as slight. Her ordering style (full order in one polite sentence, after asking the menu question) kept both conversations to two turns.
- **Confidence:** Fairly confident a pragmatic, efficiency-minded PhD student would answer similarly: small likeability/animacy bump for the expressive condition, no competence difference. A real person might not have noticed the face as clearly, especially in a two-turn conversation where she's looking away or thinking about her order. Real people tend to give less spread-out Likert answers on Godspeed items and might rate session 2 almost the same as session 1.
- **Simulation differences:** Snapshots are taken while the robot speaks, which makes the expression change much easier to spot than a live face in a 3-second utterance. No audio, so voice quality and any TTS oddness couldn't shape the impression. No speech recognition errors, so every order went through perfectly; a real participant would likely have had some misrecognition. The reported 6.5-7 s pauses had to be imagined, so their annoyance is probably underweighted.
- **Buggy or surprising behaviour:** The alternative suggestions were semantically weak both times (an oat milk latte for matcha, a mocha as the "closest match" to pumpkin spice). Also, in session 1 the robot suggested oat milk lattes, and the session 2 order card happened to be an oat milk latte. That's probably a coincidence, but worth noting. The tongue-out wink on a plain order confirmation seemed like a slightly odd expression choice. The conversations ended right after the confirmation, which was fine; there was no question about size or milk because I gave everything upfront.

---

## P05: Lukas

Order: baseline (card A) → improved (card B)

### Notes after conversation 1

# Notes, conversation 1

- super quick, like 2 turns and done. ordering was easy, it got everything right first try
- no pumpkin spice (rip), but it pitched a mocha with cinnamon instead, which was kinda smart actually, like a real barista upselling lol
- totally ignored my jokes though. "basic girl season", "my autumn is ruined" -> nothing, just straight to business. feels a bit like talking to a vending machine with a nice voice
- the wait after I stop talking is like 6 sec, which feels long when you're just sitting there staring at it. thought it didn't hear me for a sec
- face is cute, blue pixel eyes and a mouth that moves when it talks. mouth looked kinda smiley at some points? eyes basically didn't do anything. hard to say if that was "expression" or just talking animation
- overall friendly, fine, a bit boring. didn't manage to make it glitch

### Notes after conversation 2

# Notes, conversation 2

- ok this time the face was doing stuff. sat down and it had these ^ ^ happy eyes and little pink blush cheeks. I literally asked it if it was blushing lol. it didn't answer that though
- at the end it WINKED at me with its tongue out. that was funny, 10/10, felt way more like a character than the first time
- it tried to sell me the matcha ("our bestseller, let's see if your friend was right") which was kinda cheeky, at least it picked up the friend thing. still ignored the blushing question and the uni joke
- order went through fine again, large cappuccino whole milk extra shot, no mistakes
- same ~6 sec wait every time, still annoying, you just sit there and wonder if it heard you
- the text replies felt pretty similar to round 1 honestly, short and to the point. the face made the difference

### Final form

- Preferred: **2**. The second one was more fun. The face actually did stuff, happy eyes, blushing, and it winked at me at the end. Felt more like a character and less like a vending machine. Ordering was equally easy both times.
- Noticed a difference: **yes**. In the second one the face had expressions (happy eyes, pink cheeks, a wink with tongue out). In the first one it was basically just round eyes and a moving mouth. Also it was a bit more chatty about the matcha and my friend. The waiting time felt the same.
- Comments: Pretty cute robot, but it ignores basically every joke, which is a bit sad. And the pause before it answers is too long, I kept thinking it didn't hear me.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yeah, for sure. In the second round it had these ^ ^ happy eyes and pink blush pixels right when I sat down, and at the end it winked at me with a little pink tongue. I even asked it out loud if it was blushing. In the first round it was just big round eyes and a mouth that moved while talking, nothing else really.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Number 2, like 95% sure. The only reason it's not 100 is that in round 1 the mouth looked kinda smiley for a moment, but I think that was just the talking animation.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly yes. Happy eyes for "welcome in" and for hyping the matcha fit fine. The wink when it said my cappuccino is being made was a bit random, but in a funny way, not a weird way. The blushing at the very start was a bit out of nowhere, like why are you blushing, I didn't even say anything yet. But it was cute so whatever.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)?**
   Warmer and more alive, definitely. Round 2 felt like it had a personality, round 1 felt like a vending machine that talks. Not more competent though, it took the order the same way both times. And not creepy at all, it's too cartoony for that.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The waiting, honestly. Like 6 seconds every single time, and you just stare at it thinking "did it hear me?". Also that it ignores basically all my jokes. It never reacted to "basic girl season", "my autumn is ruined", the blushing thing or "uni is killing me". It only picked up on my friend and the matcha. No mistakes with the orders though, it got everything first try.

6. **One thing you'd change about the robot.**
   Make it answer faster, and give it some humor so it actually bounces back when you joke with it. If it's gonna wink at me it should be able to banter too.

### Overall experience (in character)
Fun little thing, would chat with it again. Ordering was super easy both times, no confusion at all, but the conversations were really short and kinda business-only, it just went straight for the order no matter what I said. The second round was way more entertaining because the face actually reacted, the wink got me. Biggest downside is the awkward pause before every answer. Didn't manage to make it glitch, which is a bit disappointing tbh.

### Simulation notes (out of character)
- **Traits that drove ratings/choices:** Lukas's playful, joke-testing, easily-bored nature shaped both the dialogue (banter before ordering) and the ratings: he rewards entertainment and personality, so the visibly animated face in conversation 2 pushed likeability, liveliness and "alive" up by a point or more, while competence/intelligence stayed about the same because the order handling was identical. His lack of robot anxiety kept "relaxed" and "calm" ratings steady. His irritation that jokes were ignored kept "responsive"/"intelligent" from going higher.
- **Confidence:** Moderately high that a real 22-year-old like this would prefer conversation 2 and notice the expressions (the wink and blush are hard to miss). Less sure about exact semantic-differential numbers; a real person might also rate the first conversation a bit lower overall because it was so short and flat.
- **Simulation differences:** I only saw one still frame per reply, so I could not see transitions, idle blinking, or how long each expression lasted; a live viewer might notice mismatched timing or find the face more or less expressive. No audio meant I could not judge voice prosody. My speech was transcribed perfectly, so there was no mishearing, which a real noisy-café/gaming-slang speaker might trigger. The 6 s latency was only described, not felt, so its annoyance is probably understated.
- **Buggy/surprising behaviour:** The robot never acknowledged any humor or side remarks except "my friend" in conversation 2. In conversation 2 the robot showed blush and happy eyes in its very first greeting before the user had said anything. On the matcha question it never clearly said "yes, we have it"; it called it the bestseller and nudged me toward it, which is slightly pushy. In conversation 1 it invented a "chocolate mocha with cinnamon syrup" alternative. Response latency was consistently about 6-6.5 s. Both conversations ended after just two user turns, as soon as the order was confirmed.

---

## P06: Mei

Order: improved (card A) → baseline (card B)

### Notes after conversation 1

# Notes conversation 1

- Was nervous at start but it was short and easy. Robot said hello first, so I did not need to start. Good.
- No pumpkin spice. It said mocha is "close"... I don't think mocha is like pumpkin? But ok, I did not ask more.
- It understood my order first time, even my English. I was happy about this. Voice assistant usually don't understand me.
- The waiting after I speak was long, maybe 6 seconds. I thought maybe it did not hear me and I almost say again.
- Face is cute. Eyes like smile at beginning, pink cheeks. When it said no pumpkin it looked a little bit sorry. At the end it did a wink with the tongue. A bit funny, I smiled.
- It did not say again "oat milk" exactly, it said "oat latte". I think it is ok.

### Notes after conversation 2

# Notes conversation 2

- Second time I was less nervous. I know what happens now.
- No matcha (sad, I like matcha). Then it say we have latte with oat or almond and ask me what size. I felt it want me to take latte, so I had to say sorry, no, cappuccino. A little awkward for me.
- But it said back my order all correct: large, whole milk, extra shot. Good.
- Waiting again long, maybe little longer than before. I was not sure if I should talk again.
- The face this time just round eyes, only mouth moving. No smile eyes, no pink cheeks, no wink. It looked more like a machine, a bit cold. Still polite voice.

### Final form

- Preferred: **1**. First time robot face was more cute and friendly. Smile eyes and pink cheek, and the wink at the end. I felt more relaxed. Second time also ok but the face was more plain.
- Noticed a difference: **yes**. In first conversation the face change a lot (happy, a bit sorry when no pumpkin, wink at end). In second the eyes stay same, only mouth move. Also second time the robot suggest me a latte and ask the size, I had to say no.
- Comments: Waiting before robot answer is a bit long, I was not sure if it heard me. But it understand my English well, thank you.


### Debriefing interview (in character)
1. Before the debriefing, had you noticed anything about the robot's face? What?
   Yes, a little. In the first one the eyes were like smile, with pink cheeks. When it said no pumpkin spice, it looked a bit sorry, the eyebrows. At the end it winked and showed a small tongue. In the second one the eyes were only round and did not change.

2. Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?
   Conversation 1. I am quite sure, maybe 90%.

3. Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?
   Mostly yes. Smile at hello, sorry face for no pumpkin. The wink with tongue was a bit strange for just "coming right up", but it was funny, not bad. Maybe a little too playful.

4. Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?
   Warmer and more alive. I was nervous, and the smile made me feel it is friendly, not judging me. Competent I think the same in both, it understood me both times.

5. What else shaped your impression most (the replies, mistakes, the waiting, the voice)?
   That it understood my English the first time. This made me very happy. The waiting was long, I worried it did not hear me. In the second it pushed the latte and asked size, I felt I need to say no, a little uncomfortable. And mocha is not like pumpkin spice, I think.

6. One thing you'd change about the robot.
   Answer faster. Or show something on the face when it is thinking, so I know it heard me.

### Overall experience (in character)
I was nervous before, but it was easier than I think. The robot was polite and understood me, which voice assistants usually don't. The first time felt more friendly because of the face. The second time was fine but more like a machine. Only the waiting was a bit uncomfortable for me. Thank you for having me.

### Simulation notes (out of character)
- Traits that drove ratings and choices: Mei's shyness and anxiety about her English made "it understood me first time" the dominant positive, so ease/understanding were rated high in both sessions. Her nervousness made the long silences salient and made the visible friendliness cues (smile eyes, blush, wink) feel reassuring, which pushed warmth/animacy ratings up in session 1. Her politeness kept all ratings moderate-to-positive; she wouldn't give harsh scores. Short, minimal turns kept both conversations to two exchanges.
- Confidence: moderate. A real shy participant would plausibly have similar likeability/ease scores; the size of the animacy difference between sessions is less certain, since a real person might not look at the face much while focused on remembering the order and worrying about pronunciation. The wink in particular might go unnoticed in real time.
- Simulation differences: I read clear static snapshots at the key moment of each reply, which makes expression changes much more noticeable than glancing at a live face. There was no speech recognition, so my accent and broken grammar never caused a mishearing, which for this persona would be the biggest real-world risk. The latency (6–7.5 s) was only described, not felt, so its impact is probably underestimated.
- Robot behaviour: no bugs. Minor oddities: it called mocha "close" to pumpkin spice; in session 2 it proactively offered a latte with oat/almond milk and asked for size before I had stated my order, which steered toward a different drink. In session 1 it confirmed "oat latte" rather than "oat milk latte" (fine). The session-1 closing expression was a wink with a pink tongue, slightly playful for a plain order confirmation. Response latency was consistently around 6–7.5 s.

---

## P07: Jonas

Order: baseline (card B) → improved (card A)

### Notes after conversation 1

# Notes, conversation 1

- Very quick and smooth. Three turns and done. It got the whole order in one go (size, milk, extra shot), with no follow-up questions needed.
- Nice touch that it offered a regular latte when it said no to matcha. That's what a real barista would do. The "No, we don't have matcha" was a bit blunt as the opening, though. A human would probably soften it with "sorry".
- The pauses of about 6 seconds before each answer were noticeable. In a café that would feel like a little awkward beat where you start wondering if it heard you. Not a big deal here, but I was aware of it.
- Face: three cyan LED blobs, two eyes and a mouth. Quite cute in a minimal way. The mouth shape seemed to change between replies (round, then a sort of small smile, then a wide grin at "coming right up"), but I honestly couldn't tell whether that was just the talking animation or an actual expression. The eyes stayed the same the whole time.
- Overall friendly and efficient, but it felt like a well-behaved ordering machine more than a "someone". Confirmation at the end was clear, which I liked.

### Notes after conversation 2

# Notes, conversation 2

- The face was clearly different this time. Right at the greeting the eyes were happy little arches with pink "blush" dots under them. When it said sorry about the pumpkin spice, the eyebrows tilted down into an apologetic, slightly sad look. At "coming right up" it winked and stuck out a little pink tongue.
- Most of it fit what it was saying. The apologetic brows on "sorry" worked really well, and it actually said "sorry" this time, which made the no feel softer. The wink plus tongue at the end was a bit much for confirming a latte. Cute, but it tipped into mascot territory for a second.
- Funny moment: it suggested "a regular latte with vanilla syrup" as the alternative, which was exactly my order. Probably a lucky guess, but for a second it felt like it had read my card. I laughed.
- Still about 6-7 seconds of waiting before each reply. Same as last time, slightly awkward, and I didn't notice the face doing anything during the pause apart from blinking. A "thinking" look while it waits would help.
- Felt warmer and more like a character than the first time. Ordering was just as easy.

### Final form

- Preferred: **2**. The second one felt warmer. The face reacted to what it was saying (apologetic look when it said sorry, happy eyes when it greeted me), and it softened the 'no' with a sorry, so it came across more like someone serving me than a machine taking an order. Ordering was equally easy both times, so the difference was mostly in how it felt.
- Noticed a difference: **yes**. In the second conversation the face showed clear expressions: happy arched eyes with pink blush, worried/apologetic eyebrows when it said they didn't have pumpkin spice, and a wink with a tongue out at the end. In the first one the eyes stayed as plain round dots and only the mouth shape changed, which I think was mostly the talking animation. The wording was also a bit softer the second time (it said sorry).
- Comments: The 6-7 second pause before every reply is the most noticeable thing. In a real café it would make me wonder if it heard me, and some kind of 'listening' or 'thinking' cue on the face would help. The wink and tongue at the end was a little over the top for me, so I'd keep the expressions a bit more subtle. Overall a pleasant, easy experience.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes, quite clearly in the second conversation. It greeted me with happy, arched eyes and little pink blush dots, it got tilted, apologetic eyebrows when it said they didn't have pumpkin spice, and it winked with a pink tongue out when it confirmed the order. In the first conversation the eyes were just round dots the whole time. I noticed the mouth shape changing there too (round, then a slight curve, then a wide open shape), but I put that down to the talking animation.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 2. I'm very sure, maybe 95%. The only reason I'm not at 100% is that the mouth in the first one did look a bit smiley at moments, but the eyes never changed, and the eyes carried most of the expression in the second one.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly, yes. The apologetic brows on "sorry, we don't make pumpkin spice" were the best moment. It matched the words and softened the no. The happy eyes on the greeting fit too. The wink with the tongue out at "coming right up" was the one that felt slightly off. It wasn't wrong as such, just a bit cheeky and cartoonish for confirming a latte, and it made it feel more like a mascot than a barista for a second.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   Warmer and a bit more alive, yes. Not more competent, since it handled both orders equally well. The apologetic look especially made it feel like it registered that it was disappointing me, which is a small social thing a good barista does. It never felt creepy, partly because the face is so abstract (LED dots, no attempt at a realistic face), which I think is a smart choice.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The waiting, mainly. Six or seven seconds before every reply is long in a conversation, and I didn't see anything on the face during that time to tell me it had heard me. The replies themselves were good: short, clear, and both times it offered an alternative when it didn't have what I asked for. In the second one it happened to suggest exactly the drink I was about to order, which made me laugh. The first "No, we don't have matcha" was a bit blunt compared to the "Sorry" in the second one.

6. **One thing you'd change about the robot.**
   Give it a visible "listening/thinking" state during the pause, like eyes looking up or a small animation, so the wait feels like part of the conversation and not dead air. And I'd tone the wink down a little.

### Overall experience (in character)
It was a pleasant, low-effort experience. Both orders went through on the first try, and the robot was friendly and efficient. The second conversation felt noticeably warmer, mostly because the face reacted to what was being said, and the apologetic look when it had to say no was a nice detail. I'm generally a bit wary of robots being dressed up to seem more human than they are, but this was abstract enough that the expressions read as helpful social signals rather than pretending to be a person. Only the wink tipped a little too far. The long pauses were the biggest thing holding it back from feeling like a real exchange.

### Simulation notes (out of character)
- **Traits that drove ratings/choices:** Jonas's observant, detail-oriented UX-researcher stance drove the detailed noticing of the face and timing. The "mildly critical of anthropomorphic hype" trait kept the humanlike/organic/conscious ratings moderate even in the expressive condition (q4/q10 stayed at 3/2) and produced the critique of the wink. The calm, not-easily-irritated temperament kept likeability and pleasantness high in both sessions despite the latency. The expressive condition got higher ratings mainly on animacy/liveliness and friendliness (+1 on several items) and on the face-manipulation-check items, with competence and intelligence unchanged.
- **Confidence a real person would answer similarly:** Moderately high for the direction (prefers conversation 2, notices the expressions). The size of the differences is less certain. A real participant might rate the conversation-1 face lower on q27 (I gave 3 because the mouth shape visibly varied in the snapshots) or might not notice the subtler brow change at all at normal viewing distance.
- **Simulation differences:** I saw a single static snapshot per reply instead of a live, animated face. That makes expressions easier to inspect than in real time, but I miss transitions, blinking, idle behaviour, and how the expressions moved with the speech. No audio, so I couldn't judge the voice or whether the tone matched the face. There was no mishearing (text went straight in), so both orders were understood perfectly, which a real speech pipeline might not manage, especially with "oat milk" or "extra shot". The wait times were reported as numbers, not felt, so I may have under- or over-weighted them.
- **Buggy/surprising behaviour:** (a) In the neutral session, the mouth in the snapshots took noticeably different shapes (round "O", a small upward curve, a wide D-shaped grin). This may be lip-sync frames, but the r02/r03 shapes read as smiles and could leak some expressiveness into the control condition. (b) In session 2 the robot's suggested alternative to pumpkin spice was "a regular latte with vanilla syrup", which is very close to the order card (medium oat latte with vanilla). That could be coincidence, but if the model has any access to the card contents, it is a leak worth checking. (c) Response latency was consistently about 6–7 s, and the robot never asked follow-up or clarification questions, so each conversation was only three turns. That limits how much face exposure each participant gets.

---

## P08: Karen

Order: improved (card B) → baseline (card A)

### Notes after conversation 1

# Notes, conversation 1 (Karen)

Oh, that was rather sweet! The little face is lovely - when it greeted me it had these happy curved eyes and pink cheeks, like a cartoon, and at the very end it winked at me with its tongue out. I laughed.

When it told me there was no matcha it looked a bit sorry about it, the eyes went droopy. That fit, I thought. A bit odd that it offered a mocha with oat milk as the "closest alternative" to matcha - that's not very close at all! But it was trying to help, bless it.

It didn't answer when I asked how its day was going. I suppose it's just there to make coffee, but I did notice.

The order itself was very easy, it got everything right the first time. The waiting before it answered was a little long, six or seven seconds - you start to wonder if it heard you. Otherwise very pleasant.

### Notes after conversation 2

# Notes, conversation 2 (Karen)

Still friendly, but it felt flatter this time. The face just had two round eyes the whole way through, only the mouth moved when it spoke. No little smile with the cheeks, no wink. I missed that a bit, it felt more like a machine reading out lines.

Funny moment: when it said no pumpkin spice, it suggested an oat milk latte, which was exactly what I wanted anyway. I told it it must be reading my mind.

But then it repeated my order back as "oat latte with extra shot and vanilla" - I never asked for an extra shot! I think it mixed me up with my first coffee. And then the conversation was over before I could say anything, so I couldn't correct it. Not a big disaster, I'd have drunk it, but a real barista would have got that right.

Same waiting time before it answers, six or seven seconds. You get used to it, but it is a little slow.

### Final form

- Preferred: **1**. The first one felt warmer and more alive. The little face smiled at me, looked a bit sorry when it didn't have the matcha, and winked at the end. And it got my order exactly right. In the second one it added an extra shot I didn't ask for.
- Noticed a difference: **yes**. In the first conversation the face changed - happy eyes with pink cheeks, a sad look, a wink. In the second the eyes just stayed round and plain and only the mouth moved. Also the second time it got my order slightly wrong (extra shot), maybe it remembered my first coffee.
- Comments: It's a sweet little robot and very polite. I'd like it to answer a bit faster, and it would be nice if it answered when you ask how its day is going! It should also let you correct the order before it's finished.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Oh yes, I noticed straight away. In the first conversation it had these happy curved eyes with little pink cheeks when it said hello, then it looked a bit droopy and sorry when it told me there was no matcha, and at the end it winked at me with its tongue out. In the second one the eyes were just two round blobs the whole time and only the mouth moved.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 1. I'm very sure, I'd say completely sure. It was quite obvious.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly yes. Looking sorry about the matcha fit well, and the smile at the greeting too. The wink with the tongue at the end was a bit cheeky for "your coffee is coming up", but I found it funny rather than wrong. Nothing felt out of place.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)?**
   Warmer and more alive, definitely. It felt like it was reacting to me, a bit like a person would. In the second one it felt more like a machine, like talking to my Alexa. Not creepy at all, it's a cartoon face, it's sweet. I don't think it made it seem cleverer, though.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The mistake in the second one - it added an extra shot I didn't ask for, and I couldn't correct it because it was already over. That pulled the second one down for me. Also the waiting, six or seven seconds every time, which is a bit long. And it didn't answer when I asked how its day was. The voice I didn't mind.

6. **One thing you'd change about the robot.**
   Make it answer a bit quicker, and let me check the order before it's finalised. And it could be nice to the customer back - say how its day is going!

### Overall experience (in character)
It was a lovely little experience, and the robot was very polite, which I appreciate. The first conversation was my favourite: the face was expressive and it got everything right, so it felt like a friendly barista. The second felt flatter and it muddled my order, though I wasn't cross about it. I can see why young people might enjoy talking to something like this, which is also exactly why I'd want them to remember it's a machine.

### Simulation notes (out of character)
- **Traits that drove the ratings:** Karen's warmth, agreeableness and soft spot for polite machines pushed the likeability/friendliness items high in both sessions (4-5), with the gap between sessions mostly in the animacy/anthropomorphism items. The competence and "understood me" drop in session 2 came from the order error (an extra shot that was never requested), not from the face. I let the session-2 error spill over a little into "pleasant/nice" (5 to 4), which seems plausible for an agreeable person who still notices mistakes.
- **Confidence:** Moderately confident. A warm, sentimental non-technical participant would likely notice the cartoonish expressions (cheeks, wink) and rate session 1 as more alive. The order error in session 2 is a confound: a real participant could easily attribute their preference to accuracy as much as to the face, as I did.
- **Simulation vs reality:** Static snapshots made the expression differences very salient (I saw a clearly different face in each reply), whereas live a person might miss short-lived expressions while listening to the voice. No mishearing meant the robot always got the input text verbatim. I couldn't hear the TTS voice, so voice played no real role. The 6-7 s latency was only imagined, so its annoyance is probably understated.
- **Buggy/surprising behaviour:** In session 2 the robot confirmed "medium oat latte with extra shot and vanilla syrup" though I only asked for oat milk and vanilla. The extra shot was from my session-1 order, so it looks like state or context carried over between sessions (or a hallucination). The conversation then ended on the confirmation, so the error couldn't be corrected. In session 1 the suggested "closest alternative" to a matcha latte was a mocha with oat milk, which is a slightly odd suggestion. The robot also ignored the small-talk question ("How is your day going?"). Same greeting text in both sessions.

---

## P09: Omar

Order: baseline (card A) → improved (card B)

### Notes after conversation 1

# Notes, conversation 1

- Short and done. Asked about PSL, it said no and pushed a "cozy mocha" instead. Bit of a salesy line, but fine, that's what you do at the bar too.
- Got the order right first try: medium, oat, vanilla. Repeated it back. That's the main thing.
- Didn't ask hot or iced, no name, no price. In a real shop I'd want at least hot/iced checked. Not a big deal for a latte though, hot is the default.
- The pause before each answer, like 6 seconds, is long. Behind a bar that would kill the queue.
- Face: two round blue dot-eyes and a mouth that moves when it talks. The mouth looked kind of smiley at some points, but I couldn't really tell if that was an expression or just the talking. Eyes stayed the same.
- Voice was fine, clear, a bit robotic. Overall friendly, competent enough, not very alive.

### Notes after conversation 2

# Notes, conversation 2

- Again quick. No matcha, and it offered a "classic latte that's just as cozy". A latte is not a replacement for matcha, that's a different drink entirely. Same "cozy" word as last time, feels like a script.
- Order right: large cappuccino, whole milk, extra shot. Didn't ask anything else (dry/wet, hot), but fine.
- Same ~6 second wait before it talks. Still too long.
- The face was way more active this time. Happy squinty eyes with pink cheeks at the hello, eyebrows that looked kind of apologetic when it said no matcha, and then a wink with the tongue out at "perfect". Noticed that straight away.
- The wink was a bit much, cheesy, but it made it feel more alive and friendlier than the first one. The apologetic face on the "no" actually fit.
- Voice same as before.

### Final form

- Preferred: **2**. Both got my order right, so for the job itself it was a tie. The second one just felt friendlier and more alive because the face actually reacted, like looking sorry when it didn't have matcha. The wink was a bit cheesy though.
- Noticed a difference: **yes**. In the second conversation the face showed expressions: smiling eyes with pink cheeks, eyebrows when it said no, a wink with tongue out at the end. In the first one only the mouth moved and the eyes stayed round. Same voice and same wait time in both.
- Comments: The pause before it answers is too long for a café. Also it suggested a latte instead of matcha, that's not really a substitute. And it never asked hot or iced or for a name. But it got both orders right the first time, which is more than some new baristas manage.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yeah. In the first one it was basically two round eyes and a mouth that moved when it talked. Maybe it looked a bit smiley sometimes, but I figured that was just the talking. In the second one it was obvious: squinty happy eyes with pink cheeks when it said hi, eyebrows that looked sorry when it said no matcha, and a wink with the tongue out at the end.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Two. Pretty much 100% sure.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly yes. The sorry face when it didn't have matcha fit well. The happy eyes at the greeting were fine. The wink with the tongue out on "perfect" was a bit over the top for confirming a cappuccino, kind of cheesy, but it didn't feel wrong, just a lot. It was also a bit weird that it said "just as cozy" with a latte while looking sorry. The face was apologizing better than the words were.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   Warmer and more alive, yes. Not more competent. Both times it got the order right and both times it pitched a weird substitute, so for the actual job they were the same. The face just made it feel like it was paying attention to me, a bit more like a person behind the bar.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   Getting the order right, honestly, that's what I judge any barista on. After that the waiting. Six seconds of silence every time is long, in a real shop with a queue that wouldn't work. And the suggestions: mocha for pumpkin spice is okay-ish, but latte instead of matcha doesn't make sense. Also "cozy" both times, it sounds scripted.

6. **One thing you'd change about the robot.**
   Cut the wait time. After that, have it check the basics a real barista would: hot or iced, a name, maybe the price.

### Overall experience (in character)
Quick and painless. It got both of my orders right the first time with no back and forth, which is honestly better than some people I've trained. It doesn't really know coffee, the substitute suggestions were off, and the pause before every answer is too long. The second one with the face doing things was nicer to talk to, a bit friendlier and more alive, even if the wink was cheesy. Could it do my job? The order-taking part maybe, with faster answers. The coffee part, not yet.

### Simulation notes (out of character)
- **Traits that drove ratings and choices:** Omar's barista background and focus on order accuracy drove the high "easy to order"/"understood" ratings in both sessions and the middling knowledgeable/intelligent ratings (off substitutes, repeated "cozy"). His practical, not-chatty style kept turns short (two turns per conversation). His neutral-to-positive robot attitude kept likeability at 4 in both. The expression condition moved mostly the anthropomorphism/animacy items (alive, lively, humanlike) and the face items, not competence.
- **Confidence:** Moderately confident. A real barista-engineer would probably also anchor on order correctness and notice the expressions in session 2. I'm less sure about the exact size of the shift in the Godspeed items. Some real participants rate those more flatly.
- **Simulation vs. reality:** Static snapshots, one per reply, make expression changes very salient (each one is a clean frame of the peak expression) while missing timing, transitions and blinking. A live viewer might miss brief expressions or, the other way round, notice odd transitions. I couldn't hear the voice, so voice judgements are imagined. With no speech recognition errors the ordering was easier than it would be live. The ~6 s latency was only reported as a number, so it probably felt less awkward than sitting through it would.
- **Buggy or surprising behaviour:** Nothing broke technically. Content oddities: the robot offered a "classic latte that's just as cozy" as a substitute for matcha (not a sensible substitute), used "cozy" in both sessions, and in session 2 showed a sorry/concerned brow while delivering a fairly upbeat sales line. In the session 1 snapshots the mouth shapes varied (open, smile-like curve, wide grin), probably from lip-sync, which might make the neutral condition look slightly expressive.

---

## P10: Freja

Order: improved (card A) → baseline (card B)

### Notes after conversation 1

# Notes, conversation 1

- Ordering was easy, I'll give it that. It said no pumpkin spice and offered something else, then repeated my order back correctly. Short and to the point.
- I asked if it actually likes coffee. It said "I love the art of it, really!" and went straight back to "what'll it be today?". That's not an answer, and it's a bit exactly what I don't like: a machine claiming to love something. It dodged it very smoothly.
- The face did a lot. Happy little arched eyes with pink cheeks, like blushing, right when it said it loved coffee. That felt staged, as if the blushing is there to make me like it. At one point the eyebrows went sort of apologetic when it said they don't have pumpkin spice, which fit, I suppose. At the end it winked and stuck its tongue out. Why? I just ordered a latte.
- The waiting was long-ish, around six seconds every time. I kept wondering if it had heard me.
- Overall: competent, friendly in a customer-service way, but a bit too eager to seem cute. I didn't trust the cuteness.

### Notes after conversation 2

# Notes, conversation 2

- Again quick and correct. No matcha, it got my cappuccino order right first time.
- Its alternative to matcha was a lavender cold brew, which is a strange substitute. When I asked if that was a real recommendation it said "it's a suggestion", which is at least honest, but then it added that "our regulars love the oat milk flat white". What regulars? It's a laptop. Small thing, but it's the kind of made-up friendliness I notice.
- The face was calmer this time. Round eyes, mouth moving when it talked, not much else. No blushing, no winking. I actually found that easier to sit in front of, less like it was performing for me. It also felt a bit flatter, more like a machine, but that's what it is.
- Waiting was the same, six or seven seconds before each answer. Still a little awkward.

### Final form

- Preferred: **2**. The second one felt less put on. In the first one the face kept blushing and winking and it said it loves coffee, which felt like it was trying to charm me. The second was plainer and I could just order.
- Noticed a difference: **yes**. In the first conversation the face was much more expressive: happy arched eyes, pink cheeks, eyebrows that looked apologetic, a wink with the tongue out at the end. In the second the eyes stayed round and only the mouth moved. The replies were similar, both quick and correct.
- Comments: It ordered fine, but it should not claim to love things or have regulars. The pause before each answer was a bit long.


### Debriefing interview (in character)

1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Yes, quite clearly. In the first conversation it kept changing: happy arched eyes with pink cheeks, like blushing, then sort of worried or apologetic eyebrows, and at the very end a wink with the tongue sticking out. In the second the eyes were just round and only the mouth moved when it talked.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   Conversation 1. Very sure, I'd say 95%. It was hard to miss.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Partly. The apologetic eyebrows when it said they don't have pumpkin spice fit, I suppose. The blushing when it said "I love the art of it" is what bothered me. I had just asked whether it really likes coffee, and it answered with a claim and a blush at the same time, as if the face was there to make the claim more convincing. The wink with the tongue out at the end, when it just confirmed a latte, was out of place. Nothing about my order was funny or cheeky.

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)?**
   It made it seem more lively, I can't deny that. But it didn't make me warmer towards it. It made me more suspicious. A machine that blushes is pretending to have a feeling it doesn't have, and the obvious reason to build that is to make people like it or trust it. So, a little creepier, or at least more manipulative. It didn't change how competent it seemed, both took my order the same.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The replies, mostly the small made-up things: "I love the art of it", "our regulars love the flat white". The ordering itself was fine both times, no mistakes. The waiting of six or seven seconds made it feel a bit awkward, I wasn't sure if it had heard me.

6. **One thing you'd change about the robot.**
   Let it be honest about what it is. If I ask whether it likes coffee, it can say it's a machine and doesn't taste anything. I would trust that more than a blush.

### Overall experience (in character)

It was less strange than I expected, and ordering was honestly easy both times. The robot was quick to understand me and never got the order wrong. What stayed with me is the first conversation, where the face was doing a lot of smiling and blushing and winking while it told me it loves coffee. That's exactly the kind of thing I was uneasy about before coming: a machine performing feelings to make you like it. The second, plainer version I was more comfortable with, even if it was a bit flat. I'd still rather go to a small café with a real person behind the counter.

### Simulation notes (out of character)

- **Traits that drove ratings and choices:** Freja's sensitivity to fakeness and manipulation, and her ethical unease about machines claiming feelings, drove most of it. That's why I asked the probing "do you actually like coffee?" question, and why the expressive condition got lower Natural/Fake scores and a middling "expressions matched" rating even though it looked livelier. Her coolness kept the likeability and warmth ratings mid-scale in both sessions. I rated the expressive session higher on Lively, Friendly and Alive, because those differences were visible, but the expressions themselves read to her as staged. So she preferred the neutral session.
- **Confidence:** Moderate to fairly high. Someone with strong ethical reservations about anthropomorphic AI could plausibly prefer the neutral face and still rate the expressive one as more lively. Some people like her might instead have found the expressive face simply cute and rated it more favourably on the warmth items despite their stated attitudes, so the split between "more alive" and "less natural" is a judgement call.
- **Simulation differences:** I saw single static snapshots per reply instead of a live, animating face, so I could study each expression closely (the blush pixels, the wink). In person, transitions and blinking might feel more or less natural than stills suggest. There was no audible voice, so the synthetic TTS couldn't add to the "fake" impression. There was no mishearing either, and my text went through perfectly, which made "easy to order" and "understood me" probably higher than with real speech recognition. Latency was given as a number rather than experienced.
- **Buggy or surprising behaviour:** The wink-with-tongue-out expression on a plain order confirmation ("coming right up!") seemed mismatched to the content. In session 2 the matcha substitute (lavender cold brew) was an odd suggestion, and the follow-up about "regulars" loving an oat milk flat white was a non-sequitur and a fabricated claim. In session 1 the robot sidestepped the "do you actually like coffee?" question with "I love the art of it, really!" and claimed an enjoyment it can't have. No technical failures. Response latency was a consistent 6–7 s.

---

## P11: Tomás

Order: baseline (card B) → improved (card A)

### Notes after conversation 1

# Notes conversation 1

- Fast, good. Two turns and done. I like that, I have meeting soon.
- But I forgot the extra shot!! And the robot just said "is being made" and finish, no "anything else?". In real café I would say "ah, and extra shot" at the end. Here no chance. My fault a bit, but a human barista would ask.
- No matcha, ok. Then it offers oat milk latte... strange suggestion, nothing to do with matcha, but fine, friendly.
- The waiting, 6 seconds each time. Too long. I was looking at the phone almost.
- The face: blue dots, eyes and a mouth. Mouth moved when talking, I think it looked a bit like smiling at the end. Didn't look much, honestly.
- Voice ok, normal computer voice. Friendly tone.

### Notes after conversation 2

# Notes conversation 2

- This time I said all in one go, learned from before. Got everything right: medium, oat, vanilla. Good.
- Pumpkin spice no, it offers cinnamon latte. Ok, this suggestion makes more sense than the oat latte for matcha.
- "that's my order, coming right up" - my order? Small mistake, should be "your order". Funny, didn't matter.
- Still 6, 7 seconds of waiting every time. Same as before. Annoying when you are in a hurry.
- Face: I noticed a bit more this time. At the start the eyes were like happy arches, little pink cheeks. When it said sorry the eyebrows went down a bit, like sad. At the end it winked with a pink tongue out. Ha. A bit silly but ok, cute.
- Overall quick and correct. Fine.

### Final form

- Preferred: **2**. Second one it got my whole order right and it was fast. First one I forgot the extra shot and it just finished, no 'anything else?'. Also second one the face was a bit more fun.
- Noticed a difference: **yes**. In the second the face did more things, happy eyes with pink cheeks, a sad look when it said sorry, and a wink with the tongue at the end. In the first I think only the mouth moved. Also the alternative suggestion made more sense the second time.
- Comments: Too slow to answer, 6 seconds every time is long. And it should ask 'anything else?' before it finishes the order.


### Debriefing interview (in character)
1. Before the debriefing, had you noticed anything about the robot's face? What?
   Yes, in the second one. The eyes changed: happy arches with pink cheeks at the start, then like sad eyebrows when it said sorry about the pumpkin spice, and at the end a wink with a little pink tongue. The wink I really noticed. In the first one I only saw the mouth moving, I think. But honestly I was not watching the face so much, I was thinking about my order and my meeting.

2. Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?
   The second. Quite sure, 85, 90 percent. The pink colour and the wink were clearly not in the first one.

3. Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?
   Mostly yes. The sad face with "sorry, we don't make that" fit. The wink with tongue for "coming right up" is a bit much, a bit childish, but not wrong. Nothing really creepy.

4. Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?
   A little bit warmer and more alive, yes, it made me smile once. More competent, no. Competence for me is: did I get the right coffee, fast. That came from what it said, not the face.

5. What else shaped your impression most (the replies, mistakes, the waiting, the voice)?
   The waiting, clearly. Six seconds each time, it feels long when you are in a hurry. And in the first one I forgot the extra shot and it just closed the order, no "anything else?", so I had no chance to fix it. That annoyed me more than anything with the face. Second one it got everything right, so better.

6. One thing you'd change about the robot.
   Answer faster. And ask "anything else?" before confirming. A real barista would.

### Overall experience (in character)
It was fine, quick, no big problems. Like ordering with ChatGPT but with a face. The second time went better because I said everything in one sentence and it understood all. The first time I lost my extra shot because it closed the order too early, a bit my fault but also the robot's. The pauses are too long, that's the main thing. The face is cute in the second one, I liked the wink, but for me it does not matter much, I just want my coffee right and fast.

### Simulation notes (out of character)
- Persona traits that drove ratings and choices: hurried, impatient, "doesn't care as long as it works". This made task success (getting the order right) and latency dominate the ratings far more than the face. The persona's "forgets a detail and adds it at the end" trait led me to leave out the extra shot in conversation 1, planning to add it afterwards. The robot confirmed right away and the facilitator ended the session, so the order was incomplete. That outcome drove the lower competence and ease ratings for conversation 1, not the face. In conversation 2 I gave the whole order in one utterance, partly as a learned adjustment.
- Confidence: moderate. A real distracted participant might not notice the expressions at all, especially the brief "sorry" eyebrows; the wink with pink tongue is salient enough that most would see it. The Godspeed differences between sessions (higher alive/lively/humanlike in s2) are partly confounded by the task success difference: s1 lost the extra shot, s2 was fully correct. A real person might have used the same "add it at the end" pattern both times, or neither.
- Simulation effects: I saw one static snapshot per robot turn, so I only saw expressions that happened to be on screen at those moments, and I looked at each one deliberately. A live, distracted participant would glance less but would see transitions and the idle blinking that the snapshots don't show. No audio, so the voice was imagined. There was no mishearing, because text goes straight in. In real speech recognition my accented, compressed speech might have caused errors. The waits were only stated as numbers, not experienced, but I took them into account in the ratings.
- Buggy or surprising behaviour:
  - In conversation 1 the robot confirmed immediately ("is being made!") without asking "anything else?". That ended the session before the persona could add the extra shot.
  - The matcha alternative ("a beautiful oat milk latte") is an odd substitute. The cinnamon latte suggestion for pumpkin spice was more sensible.
  - In conversation 2 the robot said "that's my order" instead of "your order", a small pronoun slip.
  - Response latency was a steady 6–6.5 s on every turn.
  - In conversation 1 (presumably neutral) the mouth shape still varied between snapshots: round, small smile-like curve, wide open. This could read as expression to some participants even though it is probably just speech animation.

---

## P12: Ingrid

Order: improved (card B) → baseline (card A)

### Notes after conversation 1

# Notes, conversation 1

What a funny little fellow. When I sat down it said hello straight away and it had little pink cheeks, like a child that has been playing outside in the cold. I could not help smiling.

I asked about the matcha latte and it said no, they don't have it, which is fine. But then it thought I wanted a drink for my granddaughter-in-law and offered her oat milk! I only mentioned her because she drinks that green stuff. So it was a bit too quick to help, like a young waiter who doesn't listen to the end of the sentence. When it said that, its eyes went big and round, like it was surprised.

The cappuccino it got right at once: large, whole milk, extra shot. Very short answers though. It did not say "anything else?" or "that will be ready soon, madam", just "is being made!" and then it was over. And at the end it winked at me with a little pink tongue out. Cheeky! I laughed.

The waiting was a little long each time, maybe 6 or 7 seconds. I was not sure if it had heard me, but I am patient. In a real café I would have started talking again.

### Notes after conversation 2

# Notes, conversation 2

This time it went very smoothly. I asked for the pumpkin spice latte and it said "Oops", they don't have it, and then it suggested a vanilla latte, which was exactly what I was going to order! I told it it must have read my mind. Then medium, oat milk, and it said "coming right up". No mix-ups at all. Very good little waiter this time.

But the face was more quiet. The eyes were just two round lights the whole time and only the mouth moved when it talked. No pink cheeks, no wink. I missed that a bit. It felt more like a machine that takes orders, very correct, but less of a little character. I said "it's me again" and it did not seem to know me, but I suppose that is too much to ask.

Again the wait before it answers, maybe six seconds. I am getting used to it now.

### Final form

- Preferred: **1**. The first time it had more personality. Pink cheeks when it said hello, big surprised eyes, and it winked at me at the end with its little tongue out, it made me laugh. It did misunderstand me once, it thought the matcha was for my granddaughter-in-law, but that was easy to fix. The second time it understood everything perfectly, but it felt more plain.
- Noticed a difference: **yes**. In the first one the face changed a lot, cheeks, surprised eyes, a wink. In the second one the eyes stayed the same round lights and only the mouth moved. The second conversation was easier though, no mix-up, and it even suggested the vanilla latte I wanted.
- Comments: A lovely little robot, very polite. The answers are very short, a real barista would chat a bit more or ask if I wanted anything else. And the waiting before it speaks is a bit long, I was not sure if it heard me. I think something like this could cheer up the old people in a care home, but it should never replace the real staff.


### Debriefing interview (in character)
1. **Before the debriefing, had you noticed anything about the robot's face? What?**
   Oh yes, I did. The first time, it had little pink cheeks when it said hello, then its eyes went big and round with the eyebrows up, like it was surprised, and at the end it winked at me with a pink tongue out. The second time I thought it was quieter. Two round eyes and a mouth that moved when it spoke, nothing more. I even wrote that I missed the cheeks.

2. **Which conversation (1 or 2) do you think was the one with expressions, and how sure are you?**
   The first one, I am quite sure. Maybe nine out of ten. The second one looked the same all the time.

3. **Did the expressions you saw fit what the robot was saying? Any moment where it felt wrong or out of place?**
   Mostly yes. The rosy cheeks when it greeted me were sweet, like it was happy to see me. The wink when it said my cappuccino was being made was cheeky, a bit like a young waiter flirting with the grandmothers. I liked it, but maybe some people would find a tongue a little silly. The big surprised eyes came when it said they had no matcha. I would have expected it to look a bit sorry, not surprised, but it was not wrong exactly. It was when it misunderstood me, so maybe it was the one who should look surprised!

4. **Did the face change how you felt about the robot (warmer, more alive, more competent, creepier, nothing)? Why?**
   Warmer and more alive, yes. With the cheeks and the wink it felt like a little character, like a child's toy that has a personality. Not creepy at all. But it did not make it seem cleverer. The second one, with the plain face, was actually the better listener.

5. **What else shaped your impression most (the replies, mistakes, the waiting, the voice)?**
   The mix-up the first time, when it thought my matcha question was for my granddaughter-in-law and offered her oat milk. That made me laugh, but it showed it doesn't always listen to the end. And the second time, when it suggested the vanilla latte that I wanted anyway, that was a nice surprise. The waiting was long-ish each time. I was not always sure it had heard me. The answers were very short too, very quick to finish.

6. **One thing you'd change about the robot.**
   Let it chat a little more, like a real person behind the counter. "Anything else for you?" or "Enjoy your day." And answer a bit faster, so you know it heard you.

### Overall experience (in character)
I had a lovely time. I have never talked to a computer before and I was a bit nervous I would say it wrong, but it was easy, you just talk like to a person. The little face was charming, especially the first time with the cheeks and the wink. My grandson will laugh when I tell him I was flirted with by a coffee machine. I still think a real person is better, and in the care homes you need real hands and real time with the old people. But something like this could make someone smile, and that is worth something.

### Simulation notes (out of character)
- **Traits that drove my choices:** Ingrid being "easily delighted", warm and chatty, and treating the robot like a nice young waiter mattered most. That is why I preferred conversation 1, even though conversation 2 went more smoothly. A personality-focused older first-timer seemed likely to value the cheeks and wink over efficiency. Her sense that robots shouldn't replace people kept the humanlike and lifelike ratings moderate (around 2–3) even when the liking ratings were high. Her lack of tech experience made her forgiving of the mix-up and the delay.
- **Confidence:** Moderate. The ratings for the expression manipulation (q27–q29) are probably realistic, because the differences in the snapshots were obvious. A real 63-year-old might prefer conversation 2 because it was easier and had no misunderstanding, so the preference could plausibly go either way. Ratings on the semantic-differential items may be less differentiated for a real participant, who might mark mostly 3s and 4s.
- **How the simulation differs:** I saw one still frame per reply instead of a live animated face, so I may have missed transitions in conversation 2 or overweighted single striking frames like the wink. With text instead of speech there was no mishearing. Ingrid's long, rambling sentences with side stories (the granddaughter-in-law, the grandson) would probably cause more speech-recognition trouble in reality. I also couldn't hear the voice, so prosody played no part. The 6.5–7 s pauses were only reported to me, so their annoyance was imagined rather than felt.
- **Buggy or surprising behaviour:** In conversation 1 the robot took a passing mention of a family member ("my granddaughter-in-law drinks it") as an order for that person, and offered oat milk that nobody had asked for. Its final reply, "A large whole milk cappuccino with extra shot is being made!", confirmed the order without checking or offering anything more. Its suggested alternatives matched order-card items: oat milk in session 1 (oat milk was on the session 2 card), and in session 2 a vanilla latte, which was exactly the card order. This may just be common defaults, but it is worth checking that card content doesn't leak into the robot's prompt. The wink with a pink tongue as a confirmation expression was a little unusual. In session 1 the "surprised" eyes appeared on a "we don't have that" reply, where "sorry" might fit better.

---
