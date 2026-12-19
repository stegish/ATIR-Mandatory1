# Impressions: P03

## Debriefing interview (in character)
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

## Overall experience (in character)
I came because my colleague asked. It was ok, not long. But I would not use this robot in a real café. Two coffees, two wrong orders. The first time I almost lost my patience, it kept offering me mocha when I said cappuccino very clear, and it even said it makes cappuccinos. The second time was quicker but still wrong, and then it winked at me. The face is a nice toy, but I want my coffee. I prefer a person.

## Simulation notes (out of character)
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
