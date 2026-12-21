# Simulated study: LLM agents as participants

A test of the study procedure with **16 simulated participants**: independent LLM
agents, each playing a different persona, who went through the full protocol with the
real robot software. It is separate from the study with people (P01–P07) reported in
`report/`: none of the numbers in the report come from it. A first run with 12 agents
(`pilot_v1/`) served as a pilot. Its problems led to the changes listed below.

> **This is not human-subject data.** Every number derived from it must be reported
> as coming from simulated (LLM-agent) participants. It can show whether the
> procedure, the manipulation and the analysis work, and how the robot behaves with
> varied users and real speech-recognition errors. It can't show how people perceive
> the robot.

## How it works (main run)

| Part of the study | In the simulation |
|---|---|
| Robot's language model, prompt, menu, history | **Real**: `AsyncLLMHandler` with the study prompt, local `nvidia-nemotron-3-nano-4b` in LM Studio |
| Greeting, tag parsing, streaming, fallback, condition switch, logging | **Real**: `main.py`'s `Robot` methods are called directly (`sim.py` subclasses `Robot` and replaces only the hardware) |
| Speech recognition | **Real ASR code on synthetic speech**: what the participant says is spoken by a Piper voice assigned to that participant (8 English voices, matched to gender, with per-person speaking rate). It passes through a room/laptop-microphone model (reverb, band-pass, background noise at 15–27 dB SNR; lower for soft or mumbling speakers) and is transcribed by the robot's own `SpeechDetector._transcribe` (Faster-Whisper `tiny.en`, int8, VAD, hallucination filter). The robot answers **what it heard**. If nothing is transcribed, it doesn't react, and after ~10 s the facilitator says "Please try saying that again." (`speech_sim.py`, `participant_voices.json`) |
| Robot voice | Not heard: the participant reads the reply text. Its timing uses the real duration of the robot's Piper voice saying it. |
| Face | **Real rendering** (`render_faces.py`, the robot's own `RobotFace` class). Per turn the participant sees three frames: while waiting (idle), while the robot spoke (with the LLM-chosen expression in the improved condition, neutral in the baseline), afterwards (idle). |
| Camera | The participant is in front of the robot throughout; the greeting comes after 0.8 s. |
| Timing | Virtual clock: real durations of the synthesised speech (participant and robot), 3 s silence timeout, measured ASR and LLM times. ASR + LLM run under a lock, so parallel participants don't slow each other down. |
| Procedure | `counterbalancing.csv` (P01–P16), the two order cards, the experimenter-script wording, the three questionnaires with the same items in the same order (scale names hidden), Form 2 filled in from memory right after each conversation, debriefing |
| Stop rule (facilitator) | The robot's `[PLAYFUL]` confirmation, or a reply that says the order is being made ("coming right up", ...) and names a drink, a size or "your ...", or 3 minutes (virtual clock) |
| Participants | 16 personas: age 19–63, 8 women, 7 men, 1 non-binary, students, staff and visitors, English from weak to native, varied attitudes to technology, conversation styles and **questionnaire response styles** (generous, midpoint-heavy, careless, confused by some word pairs, ...) |
| Agents | Half the participants were played by Claude Opus and half by Claude Sonnet, balanced across the four counterbalancing cells (`agent_models.json`), so the results don't rest on one model |
| Blinding | The agents were not told the hypotheses or the manipulation, and were told not to open any project file except their persona, the participant kit and their own folder. The condition is stored only in `.operator/`. |

## Changes after the pilot (`pilot_v1/`, 12 agents)

| Pilot problem | Change |
|---|---|
| Participants' words reached the robot as perfect text: no misrecognition, ceiling-high task ratings | Real ASR path (above) |
| One clean peak frame per reply made the expression very salient | Three-frame strip (waiting / speaking / afterwards); instructions to take it in as in a conversation |
| All agents were one model | Opus/Sonnet mix |
| Ratings very consistent (r_rb = 1.00 on 4 of 5 scales); participants could reread the transcript before rating | Persona-specific questionnaire response styles; Form 2 from memory, no rereading |
| Speaking times estimated from word counts | Real synthesised durations |
| N = 12 | N = 16 (top of the protocol's 12–16) |

The robot itself was **not changed** between the pilot and the main run (study code
frozen).

## Exclusions

One participant (the original P16) was excluded because of an operator error. The
stop rule ended a session on a reply that was not a confirmation. The rule was fixed,
every other session was re-checked against it (none changed), and P16 was replaced by
a new participant with the same profile and counterbalancing slot. Details in
`excluded/README.md`.

## Files

| Path | What |
|---|---|
| `sim.py` | The harness (state machine following the protocol) |
| `speech_sim.py` | Participant voice → room → robot ASR |
| `render_faces.py` | Renders the face frames into `faces/` |
| `participant_voices.json`, `agent_models.json` | Voice and agent model per participant |
| `participant_kit/` | What the agents were given: instructions and the forms |
| `participants/PXX/persona.md` | The persona |
| `participants/PXX/transcript_s{1,2}.md`, `view/` | What the participant experienced: replies and screen frames |
| `participants/PXX/forms/` | Questionnaire answers (JSON) |
| `participants/PXX/notes_s{1,2}.md`, `impressions.md` | Notes after each conversation and the debriefing interview |
| `participants/PXX/session_notes.md` | Operator notes, filled in from the logs by `collect.py` |
| `logs/` | Robot session logs (same JSONL format as the real robot, plus `sim_*` events with what was said vs heard) |
| `results/` | `sessions.csv`, `impressions_all.md`, `agent_reports.md`, `findings.md` |
| `../data_simulated/` | `pre.csv`, `post.csv`, `final.csv` in the real export format |
| `../../analysis/results_simulated/` | Output of `analysis/analyze.py` on the simulated data |
| `pilot_v1/`, `excluded/` | Pilot run, excluded participant |
| `voices/` | Piper voices for the participants (downloaded, not in git) |

## Re-running

```bash
lms server start && lms load nvidia-nemotron-3-nano-4b      # LM Studio on port 1234
python study/simulation/render_faces.py                     # only if the face code changed
# voices: en_US-{ryan,lessac,joe,kristin}-medium, en_GB-{alan,jenny_dioco,alba,
#         northern_english_male}-medium from huggingface.co/rhasspy/piper-voices -> voices/
# one agent per participant, prompt below
python study/simulation/collect.py
python analysis/analyze.py --data-dir study/data_simulated --log-dir study/simulation/logs \
    --out analysis/results_simulated --label "SIMULATED PARTICIPANTS (LLM agents, not people)"
```

### Agent prompt

> You are taking part in a human–robot interaction user study as a simulated
> participant. Your participant ID is **PXX**. Read your persona, then
> `participant_kit/INSTRUCTIONS.md` and `forms.md`, and follow the instructions until
> the harness says you are done. Only open the files the instructions allow. Behave
> like a real person with this persona would, not like an ideal tester. Run each `say`
> as its own command and look at the reply and the screen image before answering.
> Stay in character except in the "Simulation notes" section.

## Limitations (for the report)

- **Not people.** LLM agents share model priors, so they are less independent than 16
  people would be, even with two models. They may be more articulate and more
  "reasonable" than real participants, and they knew they were simulating a study
  participant (though not what was tested).
- **The face is seen in frames, not live.** Three still frames per turn instead of
  an animation. The agents probably still look at the face more deliberately than a
  person ordering a coffee would, so the manipulation is likely easier to notice than
  in the room.
- **Synthetic voices.** Speech-recognition errors are real errors of the robot's ASR,
  but on clear synthetic voices without real accents. For people, and especially
  non-native speakers, errors would probably be more frequent.
- **No voice for the robot.** Prosody, voice quality and audio timing were imagined
  from text.
- **Virtual time.** Durations are computed, not lived. Latency (ASR + LLM) is measured
  on this machine.
- **Personas** were written by us to cover a range of backgrounds and attitudes; they
  are not a sample of any population.
