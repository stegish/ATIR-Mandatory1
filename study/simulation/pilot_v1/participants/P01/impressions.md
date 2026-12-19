# Impressions: P01

## Debriefing interview (in character)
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

## Overall experience (in character)
It worked. Both orders were understood and confirmed correctly the first time, which is more than I can say for Siri. But it is what I expected: an LLM with a face on top. The expressions in the second round made it look friendlier and more alive, I noticed them immediately, but they did not change what it can do, and the wink was cheesy. The thing I would care about as a customer is speed and correctness, and there it was okay but slow, and it made up one small fact. Nice student project, though. The LED dot face looks good.

## Simulation notes (out of character)
- **Traits that drove ratings and choices:** scepticism toward "fake" social robots and focus on efficiency/correctness drove most of it. That is why conversation 1 was preferred despite conversation 2 being visibly more expressive, and why conversation 2 got lower ratings on Natural, Knowledgeable, Intelligent and Sensible (the matcha/"paste" error) while getting higher ratings on Lively, Humanlike, Lifelike, Friendly and the expression items. The "test it a little" trait led me to challenge the green tea latte suggestion, and that is what exposed the factual error. In conversation 1 I asked nothing extra, so the two conversations were not equally demanding. That confounds the comparison somewhat.
- **Confidence:** moderately confident. A sceptical robotics student would very likely notice the expression manipulation immediately (the blush and wink are salient) and would likely discount it. Whether he would penalise the Natural rating for the expressive condition or reward it is less certain; some would rate it higher. Preferring conversation 1 depended mainly on the factual error, which comes from my own follow-up question and not from the condition.
- **Simulation differences:** with text instead of voice there were no ASR errors, so both orders went through perfectly, which a real participant may not get. I saw one static snapshot per reply instead of continuous animation, so I could not judge transitions, timing of expression onset, blinking, or whether the mouth sync looked natural. The delays were only stated as numbers, so I imagined them and did not experience them. The neutral condition's mouth shapes in snapshots (s1_r02, s1_r03) looked somewhat like a smile/grin, which may make the neutral condition look less neutral than intended.
- **Buggy or surprising behaviour:** the robot offered a "green tea latte" as an alternative to a matcha latte, then said matcha is "ground into a paste" (it is a powder). In conversation 1 it offered a mocha as an alternative to pumpkin spice, which is an odd pairing. In s2_r03, the reply where it gave the wrong fact, the face was neutral (round eyes), while the other s2 replies had expressions; maybe deliberate, maybe the model chose neutral. The wink plus tongue on a plain order confirmation seemed mismatched to the content. Response latency went from about 6 s in conversation 1 to 7-8 s in conversation 2. That may just be longer replies, but it is a possible confound if the expression generation adds latency.
