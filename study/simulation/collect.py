#!/usr/bin/env python3
"""
Collect everything the simulated participants produced into the shapes the rest of
the project expects.

    python study/simulation/collect.py

Writes
  study/data_simulated/pre.csv, post.csv, final.csv   same columns as the real exports
                                                      (study/data_templates/), so
                                                      analysis/analyze.py reads them
  study/simulation/participants/PXX/session_notes.md  operator notes per participant,
                                                      filled in from the robot logs
  study/simulation/results/sessions.csv               one row per session
  study/simulation/results/impressions_all.md         every participant's notes,
                                                      free-text answers and debriefing
"""
import csv
import glob
import json
import os
import re
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STUDY = os.path.join(ROOT, "study")
PARTS = os.path.join(HERE, "participants")
LOGS = os.path.join(HERE, "logs")
OUT_DATA = os.path.join(STUDY, "data_simulated")
OUT = os.path.join(HERE, "results")

CARD_ITEMS = {
    "A": {"drink": r"\blatte", "size": r"\bmedium", "milk": r"\boat", "extra": r"vanilla"},
    "B": {"drink": r"cappuccino", "size": r"\blarge", "milk": r"\bwhole",
          "extra": r"extra shot|double shot|two shots|additional shot|extra espresso"},
}
OFF_MENU = {"A": r"pumpkin", "B": r"matcha"}
# Everything on the robot's menu (llm_handler.py), to spot items the participant
# didn't order in the confirmation line.
MENU = {"espresso": r"espresso", "americano": r"americano", "cappuccino": r"cappuccino",
        "latte": r"\blatte", "flat white": r"flat white", "mocha": r"mocha",
        "hot chocolate": r"hot chocolate", "small": r"\bsmall", "medium": r"\bmedium",
        "large": r"\blarge", "whole": r"\bwhole", "skim": r"\bskim", "oat": r"\boat",
        "almond": r"almond", "soy": r"\bsoy", "extra shot": CARD_ITEMS["B"]["extra"],
        "vanilla": r"vanilla", "caramel": r"caramel", "whipped cream": r"whipped"}
CARD_MENU = {"A": {"latte", "medium", "oat", "vanilla"},
             "B": {"cappuccino", "large", "whole", "extra shot"}}
# A robot reply that asks the customer about extras (a question mentioning them).
EXTRAS_Q = re.compile(r"extra|syrup|whipped|shot|anything else|add anything|something else", re.I)


def _words(t):
    return re.findall(r"[a-z0-9']+", (t or "").lower())


def wer(ref, hyp):
    """Word error rate (word-level Levenshtein / reference length)."""
    r, h = _words(ref), _words(hyp)
    if not r:
        return 0.0 if not h else 1.0
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / len(r)


def header(name):
    with open(os.path.join(STUDY, "data_templates", name)) as f:
        return f.readline().strip().split(",")


def read_json(path):
    with open(path) as f:
        return json.load(f)


def read_text(path):
    if not os.path.exists(path):
        return ""
    with open(path) as f:
        return f.read().strip()


def participants():
    return sorted(os.path.basename(p) for p in glob.glob(os.path.join(PARTS, "P*")))


def write_csv(path, cols, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def load_events(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def session_summary(path):
    ev = load_events(path)
    start = ev[0]
    end = next((e for e in ev if e["event"] == "session_end"), None)
    stop = next((e for e in ev if e["event"] == "facilitator_stop"), None)
    replies = [e["text"] for e in ev if e["event"] == "robot_reply"]
    tags = [e.get("tag") for e in ev if e["event"] == "reply_tag"]
    lat = [e["seconds"] for e in ev if e["event"] == "response_latency"]
    users = [e["text"] for e in ev if e["event"] == "user_utterance"]
    said = [e for e in ev if e["event"] == "sim_participant_said"]
    wers = [wer(e["text"], e["heard"]) for e in said]
    misheard = [e for e, w in zip(said, wers) if w > 0]
    card = start.get("card")
    confirmed = bool(stop and stop["reason"] == "order_confirmed")
    final_reply = replies[-1] if replies else ""
    missing = []
    if confirmed:
        for k, pat in CARD_ITEMS[card].items():
            if not re.search(pat, final_reply, re.I):
                missing.append(k)
    asked_extras = (any(EXTRAS_Q.search(r) and r.rstrip().endswith("?") for r in replies[:-1])
                    if confirmed else None)
    unrequested = []
    if confirmed:
        if re.search(OFF_MENU[card], final_reply, re.I):
            unrequested.append(re.search(OFF_MENU[card], final_reply, re.I).group(0).lower())
        text = re.sub(CARD_ITEMS["B"]["extra"], " ", final_reply, flags=re.I) \
            if "extra shot" not in CARD_MENU[card] else final_reply
        for item, pat in MENU.items():
            if item in CARD_MENU[card]:
                continue
            src = final_reply if item == "extra shot" else text
            if re.search(pat, src, re.I) and not (item == "espresso" and "extra shot" in CARD_MENU[card]):
                unrequested.append(item)
    return {
        "participant": start["participant"],
        "session": start["session_index"],
        "condition": start["condition"],
        "card": card,
        "end_reason": stop["reason"] if stop else ("incomplete" if not end else end["reason"]),
        "stop_rule": stop["rule"] if stop else "",
        "order_confirmed": confirmed,
        "confirmation_tagged_playful": bool(stop and stop["rule"] == "PLAYFUL tag"),
        "confirmed_order_correct": (not missing and not unrequested) if confirmed else None,
        "missing_in_confirmation": ";".join(missing),
        "unrequested_in_confirmation": ";".join(unrequested),
        "robot_asked_about_extras_before_confirming": asked_extras,
        "duration_s_virtual": end["duration_s"] if end else None,
        "user_turns": len(users),
        "robot_replies": len(tags),
        "tags": " ".join(t or "none" for t in tags),
        "untagged_replies": sum(t is None for t in tags),
        "median_latency_s": round(statistics.median(lat), 2) if lat else None,
        "llm_errors": sum(e["event"] in ("llm_error", "llm_empty_reply") for e in ev),
        "utterances": len(said),
        "utterances_misheard": len(misheard),
        "utterances_not_transcribed": sum(e["event"] == "sim_no_transcription" for e in ev),
        "asr_wer_mean": round(statistics.mean(wers), 3) if wers else None,
        "asr_examples": " | ".join(f"\"{e['text']}\" -> \"{e['heard']}\"" for e in misheard[:3]),
        "unknown_or_bare_tags": sum(e["event"] in ("unknown_tag", "bare_tag_word") for e in ev),
        "final_reply": final_reply,
    }


def yn(v):
    return {True: "Y", False: "N", None: "n/a"}[v]


def notes_md(pid, sess):
    rows = [
        ("Condition (from `counterbalancing.csv`)", "condition"),
        ("Order card", "card"),
        ("Duration (virtual clock, s)", "duration_s_virtual"),
        ("Order confirmed by the robot? (Y/N)", "order_confirmed"),
        ("Stop rule", "stop_rule"),
        ("Confirmed order correct? (Y/N)", "confirmed_order_correct"),
        ("Missing from the confirmation", "missing_in_confirmation"),
        ("Not ordered but in the confirmation", "unrequested_in_confirmation"),
        ("Robot asked about extras before confirming", "robot_asked_about_extras_before_confirming"),
        ("User turns / robot replies", None),
        ("Expression tags, in order", "tags"),
        ("Median response latency (s)", "median_latency_s"),
        ("LLM errors / fallback lines", "llm_errors"),
        ("Robot greeted correctly? (Y/N)", None),
        ("Restarts (R) and why", None),
        ("Transcription errors noticed", None),
    ]
    s = {x["session"]: x for x in sess}
    lines = [f"# Session notes: participant {pid} (simulated, filled in from the logs)", "",
             "| | Session 1 | Session 2 |", "|---|---|---|"]
    for label, key in rows:
        vals = []
        for n in (1, 2):
            x = s.get(n)
            if x is None:
                vals.append("")
            elif key is None and label.startswith("User turns"):
                vals.append(f"{x['user_turns']} / {x['robot_replies']}")
            elif key is None and label.startswith("Robot greeted"):
                vals.append("Y")
            elif key is None and label.startswith("Restarts"):
                vals.append("none")
            elif key is None:
                vals.append(f"{x['utterances_misheard']} of {x['utterances']} utterances misheard "
                            f"(mean WER {x['asr_wer_mean']}), "
                            f"{x['utterances_not_transcribed']} not transcribed")
            else:
                v = x[key]
                vals.append(yn(v) if isinstance(v, bool) or v is None else str(v))
        lines.append(f"| {label} | {vals[0]} | {vals[1]} |")
    for n in (1, 2):
        if n in s:
            lines += ["", f"Confirmation line, session {n}: \"{s[n]['final_reply']}\""]
            if s[n]["asr_examples"]:
                lines += ["", f"Misheard, session {n}: {s[n]['asr_examples']}"]
    lines += ["", "Valid for analysis? Y (simulated participant)", ""]
    return "\n".join(lines)


def main():
    os.makedirs(OUT_DATA, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    pre_rows, post_rows, final_rows, session_rows = [], [], [], []
    digest = ["# Simulated participants: notes, free-text answers and debriefing", "",
              "LLM agents playing personas, not human participants. Everything below was "
              "written in character, except the *Simulation notes* sections.", ""]
    incomplete = []
    for pid in participants():
        d = os.path.join(PARTS, pid)
        forms = os.path.join(d, "forms")
        if os.path.exists(os.path.join(forms, "pre.json")):
            pre_rows.append(read_json(os.path.join(forms, "pre.json")))
        for n in (1, 2):
            p = os.path.join(forms, f"post_s{n}.json")
            if os.path.exists(p):
                post_rows.append(read_json(p))
        if os.path.exists(os.path.join(forms, "final.json")):
            final_rows.append(read_json(os.path.join(forms, "final.json")))
        else:
            incomplete.append(pid)
        sess = [session_summary(p) for p in sorted(glob.glob(os.path.join(LOGS, f"{pid}_*.jsonl")))]
        session_rows += sess
        if sess:
            with open(os.path.join(d, "session_notes.md"), "w") as f:
                f.write(notes_md(pid, sess))

        persona = read_text(os.path.join(d, "persona.md")).splitlines()
        who = persona[0].replace("# Persona ", "") if persona else pid
        models_path = os.path.join(HERE, "agent_models.json")
        if os.path.exists(models_path):
            who += f" (agent model: {read_json(models_path).get(pid, '?')})"
        order = " → ".join(f"{x['condition']} (card {x['card']})"
                           for x in sorted(sess, key=lambda x: x["session"]))
        digest += [f"## {who}", "", f"Order: {order}", ""]
        for n in (1, 2):
            t = read_text(os.path.join(d, f"notes_s{n}.md"))
            if t:
                digest += [f"### Notes after conversation {n}", "", t, ""]
        if os.path.exists(os.path.join(forms, "final.json")):
            fr = read_json(os.path.join(forms, "final.json"))
            digest += ["### Final form", "",
                       f"- Preferred: **{fr['preferred']}**. {fr['preferred_why']}",
                       f"- Noticed a difference: **{fr['noticed_difference']}**. "
                       f"{fr['difference_description']}",
                       f"- Comments: {fr['comments'] or '-'}", ""]
        imp = read_text(os.path.join(d, "impressions.md"))
        if imp:
            imp = re.sub(r"^# .*\n", "", imp)
            digest += [re.sub(r"^## ", "### ", imp, flags=re.M), ""]
        digest += ["---", ""]

    write_csv(os.path.join(OUT_DATA, "pre.csv"), header("pre.csv"), pre_rows)
    write_csv(os.path.join(OUT_DATA, "post.csv"), header("post.csv"), post_rows)
    write_csv(os.path.join(OUT_DATA, "final.csv"), header("final.csv"), final_rows)
    if session_rows:
        write_csv(os.path.join(OUT, "sessions.csv"), list(session_rows[0]), session_rows)
    with open(os.path.join(OUT, "impressions_all.md"), "w") as f:
        f.write("\n".join(digest))
    print(f"pre: {len(pre_rows)}  post: {len(post_rows)}  final: {len(final_rows)}  "
          f"sessions: {len(session_rows)}")
    if incomplete:
        print("not finished:", ", ".join(incomplete))


if __name__ == "__main__":
    main()
