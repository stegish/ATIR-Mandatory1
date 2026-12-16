# Robot Barista: HRI assignment

A screen-based robot barista (face tracking, speech recognition, local LLM, TTS) and
a within-subjects user study comparing a **neutral face** (baseline) with
**LLM-chosen facial expressions** (improved).

## Layout

| Path | What |
|---|---|
| `advanced_topics_HRI_assignment/` | The robot. `CHANGES.md` logs every change to the provided code. |
| `study/` | Protocol, experimenter script, consent form, order cards, questionnaires, counterbalancing, data templates |
| `study/data/` | Real questionnaire exports go here (git-ignored) |
| `analysis/analyze.py` | All statistics and figures → `analysis/results/` |
| `report/` | Shared report draft, figures, guide for the individual reflections |

Git tag `baseline-barista` = the original code + barista prompt (assignment step 1).

## Run the robot

Requirements: `pip install -r advanced_topics_HRI_assignment/requirements.txt`, and
LM Studio serving `nvidia-nemotron-3-nano-4b` on port 1234.

```bash
cd advanced_topics_HRI_assignment
python main.py --participant P01 --condition baseline   # or improved
python main.py --list-mics                              # find the microphone
python main.py --mic default                            # use the system default mic
```

Keys in the robot window: **R** restart the session, **B**/**I** switch to
baseline/improved (also restarts), **Esc** quit. Logs go to
`advanced_topics_HRI_assignment/logs/` (git-ignored: they contain transcripts).

## Analyse

```bash
python analysis/analyze.py --demo          # test the pipeline on simulated data
python analysis/analyze.py                 # real data from study/data/ + logs
python analysis/analyze.py --exclude P05   # drop invalid participants
```
