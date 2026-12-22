# Individual reflection

## 1. Implementation

I had collected data from people once before, during the social robotics lectures of
a robotics summer school, but that was quick and improvised. Here I had to turn a
human-robot interaction into data that could be analysed, and that was harder than I
expected.

At first we tried to improve the robot in as many ways as possible, so that it would
differ clearly from the baseline. Later on we realised that this worked against the
goal of the study: with several changes at once, we could not tell which one caused a
difference in the participants' answers. So we changed a single feature, the facial
expression, and kept everything else identical. We chose the face because this robot
has no physical body, and in our opinion that makes the face the most visible part of
its behaviour.

The LLM chooses the expression of each reply through a tag. This way the expression
follows the content of the reply without hand-written rules, but the result depends on
how well a small (4B) model judges the situation. In the study it used mostly
APOLOGETIC and PLAYFUL, and some participants saw a playful or happy face while the
robot confirmed a wrong order. There were other limits too: the expression is only
visible while the robot speaks, and the talking mouth keeps the smiling sprite even
when the face is apologetic.

The pilot test showed a first problem. While the conversation history was stored
without the tags, the model dropped them: only 19 of 34 replies had one, so the
manipulation would have been weak. After we kept the tags in the history, every reply
in the study carried one.

There are three main things I would improve. With more graphic design work, the faces
could be clearer, with smoother and more convincing animations between them. A larger
model and a better speech-to-text system would reduce the misunderstandings, many of
which came from the LLM's answers or from Whisper's transcription, but they need more
computing power than we had for the experiment. Finally, the robot should show a happy
expression only once the order has been read back and confirmed, so that the face does
not celebrate a misunderstanding.

## 2. Experiment

We used a within-subjects design: every participant ordered a drink in both
conditions, and the order of the conditions alternated between participants. With
only seven participants, a between-subjects design would have left three or four
people per condition. The price is a novelty effect, because in the second
conversation the participant already knows what to expect. Counterbalancing spreads
this effect across the conditions, but it does not remove it. We expected the face to
raise Anthropomorphism and Animacy (H1) and Likeability (H2), but not necessarily
Perceived Intelligence (H3), because the face changes how the robot looks, not what it
understands. We expected no change in Perceived Safety or in the task (H4).

What felt strangest was running sessions with friends as participants while staying
as professional as possible. Friends may not take the study as seriously as they would
a professional one, and in a within-subjects design they can guess what changed
between the two conversations (demand characteristics). Being both the developers and
the experimenters makes this worse. We tried to reduce it by giving everyone the same
instructions and by not changing our own behaviour during the sessions.

The sample is also narrow: seven university students, all young and used to AI tools.
Even if they came from different universities and fields, they all come from the same
bubble. Already in the pilot test we noticed how slowly the robot replied. It needed
about 7 s to answer, and Whisper often misheard the drink names; six participants
complained about the waits and six about misunderstandings, in both conditions. In a
normal conversation people answer almost immediately, so a 7 s wait breaks the rhythm
whatever the face does.

If I ran the study again, I would add a condition with random expressions, to see
whether it matters that the expression fits the reply or only that the face moves. A
Wizard-of-Oz setup, where a person chooses the expression, would remove the
variability of the LLM. I would also like to test older adults with little experience
of AI. I expect the face could matter more to them, since a more human-like robot
might feel more familiar than a machine that only completes the task. It could also go
the other way, and a machine imitating emotions could feel strange to them; measuring
their attitudes with the NARS would help to tell these cases apart. Other dependent
variables would help as well: trust, how often participants smile or look at the
screen, and whether they recognise each expression ("which emotion did the robot
show?").

## 3. Results analysis

The manipulation worked: all seven participants rated the improved face as more
expressive and correctly identified the expressive conversation. The order of the
conditions did not affect the differences, and the LLM behaved similarly in both
conditions (same latency, a similar mix of tags), so the differences we found can be
attributed to the face.

The face changed some impressions and left others alone. Anthropomorphism was higher
for all seven participants and Animacy for five, Likeability rose only slightly, and
Perceived Intelligence did not change. The open answers say the same: the face
made the robot "a bit" more alive, but "not smarter". I honestly expected a clearer
difference on some scales, but the expressions were limited and the model was not very
smart. I think that if the rest of the robot had worked well, the face might have added
more. Even so, five of the seven participants preferred the expressive conversation.

For the hypotheses, H1 is supported as a tendency (higher for almost everyone, but not
significant after correction), and H2 only weakly. H3, which was only exploratory, is
not supported: the face does not change what the robot understands. H4 holds for the
task items and the latency, but not fully for Perceived Safety.

Perceived Safety was the result I did not expect: it was lower with the expressions
for four participants and equal for three. At first this surprised me, because we
expected no change (H4) and, if anything, I thought a more human-like robot would feel
safer. Looking closer, the drop comes almost entirely from one item, *Still–Surprised*, and I
think the robot's misunderstandings explain much of it. Three participants noticed the
robot winking or looking happy while it confirmed their wrong order, and an expression
at the wrong moment makes an error more visible.

With seven participants, no result could be significant after the Holm correction, but
a non-significant result does not show that there is no effect. The face makes the
robot seem more alive, but it does not fix the problems that bothered participants
most, the waiting and the misunderstandings. The next study I would run is the
comparison between fitting and random expressions, after fixing the speech recognition
and the response time.
