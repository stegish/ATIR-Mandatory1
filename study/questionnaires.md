# Questionnaires

Three forms (Google Forms is easiest). **Keep the questions in exactly this
order**: `analysis/analyze.py` reads a Google Forms CSV export by column position
(after dropping the Timestamp column), using the column names in
`data_templates/`. If you add or reorder questions, update the template header too.

Make every rating question **required**. Use linear scales from 1 to 5, with the
end labels below.

---

## Form 1: Background + NARS (once, before the first session)
Columns → `data_templates/pre.csv`

1. Participant number (short text, e.g. P07)
2. Age (number)
3. Gender (woman / man / non-binary / prefer not to say / other)
4. Field of study or work (short text)
5. How comfortable are you speaking English? (1 = not at all – 5 = very)
6. How often do you use AI chatbots (e.g. ChatGPT, Claude)? (1 = never – 5 = daily)
7. How often do you use voice assistants (e.g. Siri, Alexa)? (1 = never – 5 = daily)
8. How much experience do you have with robots? (1 = none – 5 = a lot, e.g. I build or program them)
9. How much programming experience do you have? (1 = none – 5 = a lot)

**NARS.** Instruction: *"Please indicate how much you agree with each statement."*
(1 = strongly disagree, 2 = disagree, 3 = undecided, 4 = agree, 5 = strongly agree)

10. I would feel uneasy if robots really had emotions.
11. Something bad might happen if robots developed into living beings.
12. I would feel relaxed talking with robots.
13. I would feel uneasy if I was given a job where I had to use robots.
14. If robots had emotions, I would be able to make friends with them.
15. I feel comforted being with robots that have emotions.
16. The word "robot" means nothing to me.
17. I would feel nervous operating a robot in front of other people.
18. I would hate the idea that robots or artificial intelligences were making judgments about things.
19. I would feel very nervous just standing in front of a robot.
20. I feel that if I depend on robots too much, something bad might happen.
21. I would feel paranoid talking with a robot.
22. I am concerned that robots would be a bad influence on children.
23. I feel that in the future society will be dominated by robots.

(Nomura et al., 2006. Subscales: S1 = items 4, 7, 8, 9, 10, 12; S2 = 1, 2, 11, 13, 14;
S3 = 3, 5, 6, reverse-scored. The analysis handles this.)

---

## Form 2: After each session (filled in twice)
Columns → `data_templates/post.csv`

1. Participant number (short text)
2. Which conversation was this? (1 / 2)

**Godspeed** (Bartneck et al., 2009). Instruction: *"Please rate your impression of
the robot in the conversation you just had on these scales."* Each item is a
1–5 linear scale with the left word at 1 and the right word at 5. **Don't show the
category names** (Anthropomorphism etc.) in the form.

3. Fake – Natural
4. Machinelike – Humanlike
5. Unconscious – Conscious
6. Artificial – Lifelike
7. Moving rigidly – Moving elegantly
8. Dead – Alive
9. Stagnant – Lively
10. Mechanical – Organic
11. Artificial – Lifelike
12. Inert – Interactive
13. Apathetic – Responsive
14. Dislike – Like
15. Unfriendly – Friendly
16. Unkind – Kind
17. Unpleasant – Pleasant
18. Awful – Nice
19. Incompetent – Competent
20. Ignorant – Knowledgeable
21. Irresponsible – Responsible
22. Unintelligent – Intelligent
23. Foolish – Sensible
24. Anxious – Relaxed
25. Calm – Agitated
26. Still – Surprised

(Scales: Anthropomorphism 3–7, Animacy 8–13, Likeability 14–18, Perceived
Intelligence 19–23, Perceived Safety 24–26. Items 25 and 26 are reverse-coded in the
analysis, so that a higher score always means feeling calmer/safer. The order and
wording match the sheet in the assignment appendix.)

**About the conversation.** (1 = strongly disagree – 5 = strongly agree)

27. The robot's face changed its expression during the conversation.
28. The robot's facial expressions matched what it was saying.
29. The robot's face showed emotions.
30. It was easy to order my drink.
31. The robot understood what I wanted.

(27–29 = manipulation check; 30–31 = task experience, expected equal in both conditions.)

---

## Form 3: Final (once, after both sessions)
Columns → `data_templates/final.csv`

1. Participant number (short text)
2. Which conversation did you prefer? (1 / 2 / no preference). In the export,
   map these to the values `1`, `2`, `none`.
3. Why? (paragraph)
4. Did you notice any difference between the two conversations? (yes / no)
5. If yes, what was different? (paragraph)
6. Any other comments about the robot? (paragraph)

---

## Paper fallback
If you use paper instead, type the answers into copies of the three template CSVs
in `study/data/` (one row per participant, or per participant × session for
`post.csv`), using the same column order.
