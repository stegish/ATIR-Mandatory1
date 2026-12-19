# Impressions: P08

## Debriefing interview (in character)
1. Yes, the eyes changed shape, and in the first one it had a little pink blush on its cheeks, which I thought was sweet. It also stuck its tongue out a little I think.
2. Conversation 1, I'd say. I'm fairly sure, maybe 80 percent. The second one looked calmer.
3. Mostly yes. It looked happy when it greeted me. I can't think of a moment where it felt wrong, though the tongue was a bit odd.
4. A little warmer, yes. It felt more alive, like a friendly person behind the counter. It wasn't creepy at all.
5. The polite replies, and the second time it got my order wrong (black medium instead of a latte with oat milk and vanilla). The waiting was a bit long too.
6. Make it answer a bit faster, and make sure it gets the order right.

## Overall experience (in character)
It was a pleasant little experience. The robot was polite and friendly, and I enjoyed it, a bit like talking to my Alexa but with a face. The face was charming. I'd be happy to order from it again, as long as it gets my coffee right.

## Simulation notes (out of character)
- Karen's agreeableness drove most ratings: high on friendliness, kindness, pleasantness, liking, even where the robot slipped (matcha heard as "matches", "black medium" in conv 2). I kept ratings mostly 3-5 and never went to 1.
- A real person like this would plausibly answer similarly, though real Karen might have objected out loud to the "black medium" mistake; the conversation ended right after so I could not.
- Text instead of voice, and image snapshots instead of live face, mean I saw only three frames per turn; I inferred expressiveness (blush, tongue, brows) from those. No mishearing from speech recognition occurred, but the robot did mis-hear/mis-parse "matcha" as "matches".
- Technical: the second `say` command timed out at 120 s in the foreground and moved to the background, but completed fine. Conv 1 face frames seemed more varied (blush, tongue); conv 2 looked almost neutral, with no pink details. Conv 1 robot ended the chat after one order reply; conv 2 reply said "black medium", an order error.
