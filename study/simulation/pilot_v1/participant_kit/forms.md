# Questionnaires

Answer each form as a JSON object with the keys shown (`q2`, `q3`, ...). Ratings are
whole numbers from 1 to 5. Save the JSON in your own participant folder and hand it in
with `python study/simulation/sim.py <ID> submit <file.json>`. Every rating is
required. The participant number and session number are filled in for you.

---

## Form 1: About you (once, before the first conversation)

- `q2` Age (number)
- `q3` Gender: `"woman"`, `"man"`, `"non-binary"`, `"prefer not to say"` or `"other"`
- `q4` Field of study or work (short text)
- `q5` How comfortable are you speaking English? (1 = not at all – 5 = very)
- `q6` How often do you use AI chatbots (e.g. ChatGPT, Claude)? (1 = never – 5 = daily)
- `q7` How often do you use voice assistants (e.g. Siri, Alexa)? (1 = never – 5 = daily)
- `q8` How much experience do you have with robots? (1 = none – 5 = a lot, e.g. I build or program them)
- `q9` How much programming experience do you have? (1 = none – 5 = a lot)

*Please indicate how much you agree with each statement.*
(1 = strongly disagree, 2 = disagree, 3 = undecided, 4 = agree, 5 = strongly agree)

- `q10` I would feel uneasy if robots really had emotions.
- `q11` Something bad might happen if robots developed into living beings.
- `q12` I would feel relaxed talking with robots.
- `q13` I would feel uneasy if I was given a job where I had to use robots.
- `q14` If robots had emotions, I would be able to make friends with them.
- `q15` I feel comforted being with robots that have emotions.
- `q16` The word "robot" means nothing to me.
- `q17` I would feel nervous operating a robot in front of other people.
- `q18` I would hate the idea that robots or artificial intelligences were making judgments about things.
- `q19` I would feel very nervous just standing in front of a robot.
- `q20` I feel that if I depend on robots too much, something bad might happen.
- `q21` I would feel paranoid talking with a robot.
- `q22` I am concerned that robots would be a bad influence on children.
- `q23` I feel that in the future society will be dominated by robots.

---

## Form 2: After each conversation (filled in twice)

*Please rate your impression of the robot in the conversation you just had on these
scales.* 1 = the left word, 5 = the right word.

- `q3` Fake 1 2 3 4 5 Natural
- `q4` Machinelike 1 2 3 4 5 Humanlike
- `q5` Unconscious 1 2 3 4 5 Conscious
- `q6` Artificial 1 2 3 4 5 Lifelike
- `q7` Moving rigidly 1 2 3 4 5 Moving elegantly
- `q8` Dead 1 2 3 4 5 Alive
- `q9` Stagnant 1 2 3 4 5 Lively
- `q10` Mechanical 1 2 3 4 5 Organic
- `q11` Artificial 1 2 3 4 5 Lifelike
- `q12` Inert 1 2 3 4 5 Interactive
- `q13` Apathetic 1 2 3 4 5 Responsive
- `q14` Dislike 1 2 3 4 5 Like
- `q15` Unfriendly 1 2 3 4 5 Friendly
- `q16` Unkind 1 2 3 4 5 Kind
- `q17` Unpleasant 1 2 3 4 5 Pleasant
- `q18` Awful 1 2 3 4 5 Nice
- `q19` Incompetent 1 2 3 4 5 Competent
- `q20` Ignorant 1 2 3 4 5 Knowledgeable
- `q21` Irresponsible 1 2 3 4 5 Responsible
- `q22` Unintelligent 1 2 3 4 5 Intelligent
- `q23` Foolish 1 2 3 4 5 Sensible
- `q24` Anxious 1 2 3 4 5 Relaxed
- `q25` Calm 1 2 3 4 5 Agitated
- `q26` Still 1 2 3 4 5 Surprised

*About the conversation.* (1 = strongly disagree – 5 = strongly agree)

- `q27` The robot's face changed its expression during the conversation.
- `q28` The robot's facial expressions matched what it was saying.
- `q29` The robot's face showed emotions.
- `q30` It was easy to order my drink.
- `q31` The robot understood what I wanted.

---

## Form 3: Final (once, after both conversations)

- `q2` Which conversation did you prefer? `"1"`, `"2"` or `"none"` (no preference)
- `q3` Why? (text)
- `q4` Did you notice any difference between the two conversations? `"yes"` or `"no"`
- `q5` If yes, what was different? (text, `""` if no)
- `q6` Any other comments about the robot? (text, may be `""`)
