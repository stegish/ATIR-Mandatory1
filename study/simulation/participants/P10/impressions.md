# Impressions: P10

## Debriefing interview (in character)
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

## Overall experience (in character)
It was fine, and I got both orders through without problems, which I suppose is the main thing. But I didn't enjoy talking to it. The first time it tried hard to be charming, with the passion talk and the winking face, and that's exactly the kind of thing that makes me uneasy about these systems, because it acts out feelings to make you like it. The second time was plainer and I preferred it, even though it was just as much a machine. I'd still rather order from a person in a small café.

## Simulation notes (out of character)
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
