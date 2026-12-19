# Agents' end-of-run reports

What each simulated participant reported back to the operator after finishing
(condensed). Out of character, so these are the agents' observations as testers,
not participant data. Checked against the logs: notes in *italics*.

| ID | Persona | Order | Report |
|---|---|---|---|
| P01 | Mikkel, sceptical robotics MSc | B→I | Both orders correct. In s2 the robot offered a "green tea latte" instead of matcha and, when pressed, said matcha is "ground into a paste". Preferred s1 (faster, no mistakes) although s2 was livelier. Latency ~6 s in s1, 7–8 s in s2. The neutral open-mouth frames look a bit like a grin. |
| P02 | Sofia, warm psychology exchange student | I→B | s1 correct and expressive. In s2 "do you have matcha latte?" was taken as an order and confirmed ("extra shot ... on the house"), and the session ended without the card's order. Asked whether the card leaks into the robot. *It doesn't: the history is empty at the start of each session and "extra shot" is on the menu in the prompt.* Compliment ("you're cute") ignored. |
| P03 | Henrik, 58, sceptical finance clerk | B→I | Both correct, three replies each. Odd sound-alike substitutes (mocha for matcha, caramel for pumpkin spice). Found the tongue-out wink an unusual face for a confirmation. No preference. |
| P04 | Aisha, efficient PhD engineer | I→B | Both correct on the first try. Substitutes didn't fit (oat latte for matcha, mocha for pumpkin spice). Slight preference for the expressive session; same competence ratings. Latency 6.5–7 s. |
| P05 | Lukas, jokey software student | B→I | Both correct. s1 suggested a "chocolate mocha with cinnamon syrup" (not on the menu); s2 called matcha "our bestseller". Jokes mostly ignored. Noticed the robot blushing at the greeting before he had said anything. |
| P06 | Mei, shy non-native speaker | I→B | Both correct in two exchanges. In s2 the robot asked for size before she had ordered anything. Called a mocha "close" to pumpkin spice. Preferred the expressive session (~90 % sure which it was). |
| P07 | Jonas, UX researcher | B→I | Both correct. s2's alternative ("regular latte with vanilla syrup") matched the card almost exactly; asked whether the card leaks. *It doesn't, see P02.* Neutral mouth shapes can read as smiles. Found the wink over the top. |
| P08 | Karen, warm teacher | I→B | s1 correct. s2 confirmed "medium oat latte with **extra shot** and vanilla syrup"; the extra shot was never ordered. Suspected carry-over from s1. *Checked: the s2 history holds only s2 turns, so the model invented it.* Small talk ("How is your day going?") ignored. |
| P09 | Omar, barista-engineer | B→I | Both correct on the first try. Substitutes were "cozy mocha" and "a classic latte that's just as cozy"; "cozy" in both sessions. Judged competence on order accuracy only. |
| P10 | Freja, ethics-minded philosophy student | I→B | Both correct. In s1 the robot answered "do you actually like coffee?" with "I love the art of it" plus a blush, which she found manipulative, so she preferred the neutral s2. s2 suggested a "lavender cold brew" and claimed "our regulars love the oat milk flat white". |
| P11 | Tomás, hurried postdoc | B→I | s1: left the extra shot for the end (persona habit), but the robot confirmed without "anything else?" and the session ended, so the order was incomplete. s2 correct (cinnamon latte suggested). Said "that's my order" instead of "your order". |
| P12 | Ingrid, 63, retired nurse | I→B | s1: a mention of her granddaughter-in-law made the robot offer *her* a drink; correct after she clarified. s2 smooth; the robot itself suggested a vanilla latte (the card order). Each reply was a single sentence with no "anything else?". |

**Common to all:** no harness errors and no LLM errors. Latency was a steady ~6–7 s
(median 6.5 s). Three agents (P02, P07, P12) suspected the robot could see the order
card, because its suggestions often contained card items. It can't. The cards were
built only from menu items, so the model naturally names them.
