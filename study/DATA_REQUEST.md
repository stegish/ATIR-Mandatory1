# Data needed from the real sessions (P01–P07)

Section 4 of the report has to be recomputed from the raw data with
`analysis/analyze.py`. The numbers in it now cannot be checked without these files.
Please send everything below **unedited**: raw exports and log files exactly as they
were written, no averages or tables computed by hand.

## 1. Questionnaires (3 CSV files)

Google Forms → Responses → Download CSV, one file per form. The Timestamp column can
stay: the script drops it. Questions must be in the order of `study/questionnaires.md`.

| File | Rows | Content |
|---|---|---|
| `pre.csv` | 7 (one per participant) | ID, age, gender, field, 5 background items, NARS 1–14 |
| `post.csv` | 14 (participant × session) | ID, session (1 or 2), 24 Godspeed items, 3 manipulation-check items, 2 task items |
| `final.csv` | 7 | ID, preferred session (`1`, `2` or `none`), why, noticed a difference (yes/no), what, comments |

Participant IDs P01–P07 must match `study/counterbalancing.csv` (P01 baseline first
with card A, P02 improved first with card A, P03 baseline first with card B, and so on).
`session` in `post.csv` is the session number (1 = first conversation), not the condition.

## 2. Robot logs (14 `.jsonl` files)

The whole folder `advanced_topics_HRI_assignment/logs/` from the laptop that ran the
robot. One file per conversation, written automatically by `main.py --participant P0X
--condition baseline|improved` and named `P0X_<condition>_<date-time>.jsonl`. Also send
restarted or aborted runs: the script keeps the last session with at least one
user turn and ignores the rest. The durations, turns, latencies, tags, the Whisper
transcriptions and the confirmed orders in the report all come from these files.

## 3. Session notes (7 sheets, a photo or a scan is enough)

The filled-in `study/session_notes_template.md`, one per participant. We need from them:
- whether each confirmed order matched the card, and what was wrong;
- **debriefing**: which conversation the participant named as the expressive one,
  and their confidence in % (not in any form, only in the notes);
- comments made during the debriefing (the report quotes them);
- room, date, session length, restarts, anything that deviated from the script.

## 4. Robot configuration actually used

From the laptop that ran the sessions:
- `silence_timeout` in `advanced_topics_HRI_assignment/main.py` (around line 340).
  Our copy says `3.0`; the report says 1.5 s. The report must state the value used.
- Output of `git log -1 --oneline` and `git status` in the project folder (which code ran).
- The LLM model loaded in LM Studio.

Signed consent forms stay with you: just confirm that all 7 exist. Don't send them.

---

## Example of the format: SIMULATED data, not real

These lines come from the pilot with **LLM agents** (`study/data_simulated/`,
`study/simulation/logs/`). They only show what the files look like. **They must never
be mixed with, or used in place of, the real data.**

`pre.csv` (header + 1 row):
```
participant,age,gender,field_of_study,english_comfort,ai_chatbot_use,voice_assistant_use,robot_experience,programming_experience,nars_1,nars_2,nars_3,nars_4,nars_5,nars_6,nars_7,nars_8,nars_9,nars_10,nars_11,nars_12,nars_13,nars_14
P01,24,man,MSc Robotics,5,5,2,5,5,2,2,4,1,2,2,1,1,3,1,3,1,2,2
```

`post.csv` (2 rows, the same participant in sessions 1 and 2; header as in
`study/data_templates/post.csv`):
```
P01,1,2,2,1,2,2,2,3,1,2,3,3,3,4,3,3,3,3,3,3,3,3,3,2,2,3,3,2,4,3
P01,2,2,2,1,2,3,3,4,1,2,3,3,3,4,3,3,3,4,3,3,3,3,3,2,3,4,3,3,4,4
```

`final.csv` (1 row, shortened):
```
participant,preferred,preferred_why,noticed_difference,difference_description,comments
P01,2,"It got my order right. In the first one it confirmed a ""medium large"" latte ...",yes,"The face did more in the second conversation ...","The waiting time before each answer (6-7 seconds) is too long ..."
```

Robot log `P01_baseline_….jsonl` (the first lines; one JSON event per line; the
`sim_participant_said` line exists only in the simulation):
```
{"t": 0.0, "event": "session_start", "participant": "P01", "condition": "baseline", "session_index": 1, "card": "A"}
{"t": 0.8, "event": "greeting", "text": "Hi! What can I make you today?"}
{"t": 10.607, "event": "user_utterance", "text": "Hi, do you have pumpkin spice latte?", "turn": 1}
{"t": 12.114, "event": "reply_tag", "tag": "APOLOGETIC"}
{"t": 14.059, "event": "robot_reply", "text": "We don't have pumpkin spice, but a regular latte with caramel syrup is our closest match."}
{"t": 14.059, "event": "response_latency", "seconds": 6.755}
{"t": 30.184, "event": "user_utterance", "text": "Okay, no. Then I'll take a medium-larty with oat milk and vanilla syrup.", "turn": 2}
{"t": 32.088, "event": "reply_tag", "tag": "PLAYFUL"}
{"t": 33.48, "event": "robot_reply", "text": "Medium large latte with oat milk and vanilla syrup, being made!"}
```

## What happens next

Put the CSVs in `study/data/` and the logs in `advanced_topics_HRI_assignment/logs/`,
then run `python analysis/analyze.py`. It writes `analysis/results/` (`summary.md`,
tables, and the figure the report needs, `fig_godspeed_paired_report.png`). Section 4 is then
rewritten from `summary.md`.
