#!/usr/bin/env python3
"""
Analysis of the robot-barista study (baseline = neutral face vs improved =
LLM-chosen facial expressions, within-subjects).

Inputs (see study/questionnaires.md and study/data_templates/):
    study/counterbalancing.csv            participant -> condition/card per session
    study/data/pre.csv                    background + NARS (one row per participant)
    study/data/post.csv                   Godspeed + checks (one row per participant x session)
    study/data/final.csv                  preference / noticed difference
    advanced_topics_HRI_assignment/logs/  robot session logs (*.jsonl)
Google Forms CSV exports can be used directly: the Timestamp column is dropped and
the columns are renamed by position to the template names.

Outputs: analysis/results/ (summary.md, CSV tables, PNG figures)

Usage:
    python analysis/analyze.py                  # real data
    python analysis/analyze.py --exclude P03    # drop invalid participants
    python analysis/analyze.py --demo           # simulated data, to test the pipeline
"""
import argparse
import glob
import json
import os
import sys
import tempfile
from collections import Counter

import numpy as np
import pandas as pd
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY = os.path.join(ROOT, "study")
TEMPLATES = os.path.join(STUDY, "data_templates")

CONDITIONS = ["baseline", "improved"]
COND_LABEL = {"baseline": "Baseline", "improved": "Improved"}
# Categorical slots 1-2 of the reference palette (validated); text in text inks.
COND_COLOR = {"baseline": "#257de0", "improved": "#f47230"}
TEXT, TEXT2, GRID, LINE = "#191919", "#666666", "#e6e6e6", "#b3b3b3"

GODSPEED = {
    "Anthropomorphism": ["gs_anth_fake_natural", "gs_anth_machinelike_humanlike",
                         "gs_anth_unconscious_conscious", "gs_anth_artificial_lifelike",
                         "gs_anth_rigid_elegant"],
    "Animacy": ["gs_anim_dead_alive", "gs_anim_stagnant_lively", "gs_anim_mechanical_organic",
                "gs_anim_artificial_lifelike", "gs_anim_inert_interactive",
                "gs_anim_apathetic_responsive"],
    "Likeability": ["gs_like_dislike_like", "gs_like_unfriendly_friendly", "gs_like_unkind_kind",
                    "gs_like_unpleasant_pleasant", "gs_like_awful_nice"],
    "Perceived Intelligence": ["gs_int_incompetent_competent", "gs_int_ignorant_knowledgeable",
                               "gs_int_irresponsible_responsible",
                               "gs_int_unintelligent_intelligent", "gs_int_foolish_sensible"],
    "Perceived Safety": ["gs_safe_anxious_relaxed", "gs_safe_calm_agitated",
                         "gs_safe_still_surprised"],
}
# On the assignment's sheet these two run from the "safe" pole to the "unsafe" pole.
REVERSED = ["gs_safe_calm_agitated", "gs_safe_still_surprised"]

SINGLE_ITEMS = {
    "MC: face changed": "mc_face_changed",
    "MC: face matched speech": "mc_face_matched",
    "MC: face showed emotions": "mc_face_emotions",
    "Task: easy to order": "task_easy",
    "Task: robot understood": "task_understood",
}

NARS = {"S1 (interaction situations)": [4, 7, 8, 9, 10, 12],
        "S2 (social influence)": [1, 2, 11, 13, 14],
        "S3 (emotions in interaction)": [3, 5, 6]}
NARS_REVERSED = [3, 5, 6]


# ---------------------------------------------------------------- loading

def template_columns(name):
    with open(os.path.join(TEMPLATES, name)) as f:
        return f.readline().strip().split(",")


def load_table(path, template):
    cols = template_columns(template)
    df = pd.read_csv(path, dtype=str)
    if list(df.columns) != cols:
        if len(df.columns) == len(cols) + 1:
            df = df.iloc[:, 1:]  # Google Forms "Timestamp" column
        if len(df.columns) != len(cols):
            sys.exit(f"{path}: expected {len(cols)} columns like {template} "
                     f"(got {len(df.columns)}). See study/questionnaires.md.")
        print(f"  {os.path.basename(path)}: renamed columns by position to {template} header")
        df.columns = cols
    df["participant"] = df["participant"].str.strip().str.upper()
    for c in df.columns:
        if c.startswith(("gs_", "mc_", "task_", "nars_", "age", "english", "ai_",
                         "voice_", "robot_", "programming_")) or c == "session":
            df[c] = pd.to_numeric(df[c].str.extract(r"(\d+(?:\.\d+)?)")[0], errors="coerce")
    return df


def load_schedule():
    s = pd.read_csv(os.path.join(STUDY, "counterbalancing.csv"), dtype=str)
    s["participant"] = s["participant"].str.upper()
    return s.set_index("participant")


# ---------------------------------------------------------------- stats helpers

def cronbach_alpha(items: pd.DataFrame):
    items = items.dropna()
    k = items.shape[1]
    if k < 2 or len(items) < 3:
        return np.nan
    total_var = items.sum(axis=1).var(ddof=1)
    if total_var == 0:
        return np.nan
    return k / (k - 1) * (1 - items.var(ddof=1).sum() / total_var)


def rank_biserial(diff):
    d = np.asarray(diff, dtype=float)
    d = d[d != 0]
    if len(d) == 0:
        return 0.0
    ranks = stats.rankdata(np.abs(d))
    return (ranks[d > 0].sum() - ranks[d < 0].sum()) / ranks.sum()


def wilcoxon(a, b):
    """Paired test of a vs b. Returns (W, p, r_rb, n_nonzero)."""
    # Round so equal differences of item means (e.g. 3.2-2.6 and 4.0-3.4) tie exactly.
    diff = np.round(np.asarray(a, float) - np.asarray(b, float), 9)
    nz = int((diff != 0).sum())
    if nz == 0:
        return np.nan, 1.0, 0.0, 0
    res = stats.wilcoxon(diff, zero_method="wilcox")
    return res.statistic, res.pvalue, rank_biserial(diff), nz


def holm(pvals):
    p = np.asarray(pvals, float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    running = 0.0
    m = len(p)
    for i, idx in enumerate(order):
        running = max(running, min(1.0, (m - i) * p[idx]))
        adj[idx] = running
    return adj


def mode_of(values):
    v = pd.Series(values).dropna().round().astype(int)
    if v.empty:
        return np.nan
    counts = v.value_counts()
    top = counts[counts == counts.max()].index.sort_values()
    return "/".join(str(x) for x in top)


def fmt(x, nd=2):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    if isinstance(x, (int, np.integer)):
        return str(x)
    return f"{x:.{nd}f}"


def fmt_p(p):
    if p is None or np.isnan(p):
        return "–"
    return "< .001" if p < 0.001 else f"{p:.3f}"


def md_table(df: pd.DataFrame):
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, row in df.iterrows():
        out.append("| " + " | ".join(str(v) for v in row.values) + " |")
    return "\n".join(out)


# ---------------------------------------------------------------- logs

def load_logs(log_dir, participants):
    rows = []
    for path in sorted(glob.glob(os.path.join(log_dir, "*.jsonl"))):
        events = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        events.append(json.loads(line))
                    except json.JSONDecodeError:
                        pass
        start = next((e for e in events if e["event"] == "session_start"), None)
        if not start:
            continue
        pid = str(start.get("participant", "")).upper()
        if pid not in participants:
            continue
        end = next((e for e in events if e["event"] == "session_end"), None)
        tags = [e.get("tag") for e in events if e["event"] == "reply_tag"]
        lat = [e["seconds"] for e in events if e["event"] == "response_latency"]
        confirmed = next((e["t"] for e in events
                          if (e["event"] == "reply_tag" and e.get("tag") == "PLAYFUL")
                          or (e["event"] == "late_tag" and e.get("tag") == "PLAYFUL")), None)
        first_user = next((e["t"] for e in events if e["event"] == "user_utterance"), None)
        rows.append({
            "file": os.path.basename(path),
            "participant": pid,
            "condition": start.get("condition"),
            "session_index": start.get("session_index"),
            "duration_s": end.get("duration_s", end["t"]) if end else (events[-1]["t"] if events else np.nan),
            "user_turns": sum(e["event"] == "user_utterance" for e in events),
            "robot_replies": len(tags),
            "tagged_replies": sum(t is not None for t in tags),
            "non_neutral_tags": sum(t not in (None, "NEUTRAL") for t in tags),
            "tag_counts": dict(Counter(t or "none" for t in tags)),
            "median_latency_s": float(np.median(lat)) if lat else np.nan,
            "time_to_first_confirmation_s": (confirmed - first_user)
                if confirmed is not None and first_user is not None else np.nan,
            "llm_errors": sum(e["event"] in ("llm_error", "llm_empty_reply") for e in events),
        })
    df = pd.DataFrame(rows)
    if df.empty:
        return df, 0
    # A restart (R) creates a new log: keep the last session per participant x
    # condition that actually had a conversation.
    df = df[df["user_turns"] > 0].sort_values("file")
    kept = df.groupby(["participant", "condition"]).tail(1)
    return kept, len(df) - len(kept)


# ---------------------------------------------------------------- figures

def style_axes(ax):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(LINE)
    ax.tick_params(colors=TEXT2, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def paired_panels(wide_by_measure, path, title, note=None, for_report=False):
    """One panel per measure: each participant's two ratings joined by a line,
    with the median of each condition as a short black bar.
    for_report: no title or explanation (the report's caption gives them) and larger
    text, for a figure set at full text width. A data label (note) is still drawn."""
    names = list(wide_by_measure)
    fs = 1.35 if for_report else 1.0
    fig, axes = plt.subplots(1, len(names),
                             figsize=(2.3 * len(names) + 0.6, 3.0 if for_report else 3.6),
                             sharey=True, dpi=200)
    axes = np.atleast_1d(axes)
    rng = np.random.default_rng(0)
    for ax, name in zip(axes, names):
        wide = wide_by_measure[name]
        jitter = rng.uniform(-0.06, 0.06, size=len(wide))
        for j, (_, row) in enumerate(wide.iterrows()):
            ax.plot([0 + jitter[j], 1 + jitter[j]], [row["baseline"], row["improved"]],
                    color=LINE, linewidth=1, zorder=1)
        for x, cond in enumerate(CONDITIONS):
            ax.scatter(x + jitter, wide[cond], s=36, color=COND_COLOR[cond],
                       edgecolor="white", linewidth=1.5, zorder=2)
            med = wide[cond].median()
            ax.plot([x - 0.22, x + 0.22], [med, med], color=TEXT, linewidth=2.5, zorder=3,
                    solid_capstyle="round")
        ax.set_xticks([0, 1], [COND_LABEL[c] for c in CONDITIONS])
        ax.set_xlim(-0.5, 1.5)
        ax.set_ylim(0.8, 5.2)
        ax.set_yticks([1, 2, 3, 4, 5])
        ax.set_title(name, fontsize=10 * fs, color=TEXT)
        style_axes(ax)
        ax.tick_params(labelsize=9 * fs)
    axes[0].set_ylabel("Rating (1–5)", color=TEXT2, fontsize=9 * fs)
    if for_report:
        if note:
            fig.text(0.01, 0.005, note, fontsize=8 * fs, color=TEXT2, ha="left", va="bottom")
        fig.tight_layout(rect=(0, 0.05 if note else 0, 1, 1))
        fig.savefig(path, facecolor="white")
        plt.close(fig)
        return
    fig.suptitle(title, fontsize=11, color=TEXT, x=0.01, ha="left")
    caption = "Lines join each participant's two ratings; black bars are medians."
    if note:
        caption = note + "  " + caption
    fig.text(0.01, 0.005, caption, fontsize=8, color=TEXT2, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def difference_plot(wide_by_measure, path, title, note=None):
    """Improved minus baseline per participant, one row per measure."""
    names = list(wide_by_measure)
    fig, ax = plt.subplots(figsize=(6.4, 0.55 * len(names) + 1.3), dpi=200)
    rng = np.random.default_rng(1)
    for i, name in enumerate(names):
        wide = wide_by_measure[name]
        d = (wide["improved"] - wide["baseline"]).values
        y = len(names) - 1 - i
        ax.scatter(d, y + rng.uniform(-0.12, 0.12, len(d)), s=30, color=COND_COLOR["improved"],
                   edgecolor="white", linewidth=1.2, zorder=2)
        med = np.median(d) if len(d) else np.nan
        ax.plot([med, med], [y - 0.28, y + 0.28], color=TEXT, linewidth=2.5, zorder=3,
                solid_capstyle="round")
    ax.axvline(0, color=TEXT2, linewidth=1, zorder=1)
    ax.set_yticks(range(len(names)), list(reversed(names)))
    ax.set_xlabel("Improved − baseline (scale points)", color=TEXT2, fontsize=9)
    lim = max(1.0, np.nanmax([np.abs((w["improved"] - w["baseline"]).values).max()
                              for w in wide_by_measure.values() if len(w)] + [1.0]) + 0.3)
    ax.set_xlim(-lim, lim)
    style_axes(ax)
    ax.yaxis.grid(False)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.text(lim * 0.98, len(names) - 0.4, "favours improved →", ha="right", fontsize=8, color=TEXT2)
    ax.text(-lim * 0.98, len(names) - 0.4, "← favours baseline", ha="left", fontsize=8, color=TEXT2)
    fig.suptitle(title, fontsize=11, color=TEXT, x=0.01, ha="left")
    caption = "Dots are participants; black bars are medians."
    if note:
        caption = note + "  " + caption
    fig.text(0.01, 0.005, caption, fontsize=8, color=TEXT2, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    fig.savefig(path, facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- demo data

def make_demo(dirpath, n=12, seed=7):
    """Simulated answers with a small built-in effect, only to test the pipeline."""
    rng = np.random.default_rng(seed)
    sched = load_schedule()
    pids = list(sched.index[:n])
    post_cols = template_columns("post.csv")
    pre_cols = template_columns("pre.csv")
    effect = {"anth": 0.6, "anim": 0.7, "like": 0.4, "int": 0.2, "safe": 0.0}
    post, pre, final = [], [], []
    for p in pids:
        person = rng.normal(0, 0.5)
        for session in (1, 2):
            cond = sched.loc[p, f"session{session}_condition"]
            row = {"participant": p, "session": session}
            for c in post_cols[2:]:
                base = 3.0 + person
                if c.startswith("gs_"):
                    key = c.split("_")[1]
                    base += effect[key] * (cond == "improved")
                    if c in REVERSED:
                        base = 6 - base
                elif c.startswith("mc_"):
                    base = 2.2 + 2.0 * (cond == "improved")
                else:
                    base = 3.8
                row[c] = int(np.clip(round(base + rng.normal(0, 0.8)), 1, 5))
            post.append(row)
        pre_row = {"participant": p, "age": int(rng.integers(20, 30)),
                   "gender": rng.choice(["woman", "man"]), "field_of_study": "CS"}
        for c in pre_cols[4:]:
            pre_row[c] = int(rng.integers(1, 6))
        pre.append(pre_row)
        imp_session = 1 if sched.loc[p, "session1_condition"] == "improved" else 2
        final.append({"participant": p,
                      "preferred": rng.choice([str(imp_session), str(3 - imp_session), "none"],
                                              p=[0.6, 0.25, 0.15]),
                      "preferred_why": "", "noticed_difference": rng.choice(["yes", "no"], p=[0.7, 0.3]),
                      "difference_description": "", "comments": ""})
    pd.DataFrame(post, columns=post_cols).to_csv(os.path.join(dirpath, "post.csv"), index=False)
    pd.DataFrame(pre, columns=pre_cols).to_csv(os.path.join(dirpath, "pre.csv"), index=False)
    pd.DataFrame(final, columns=template_columns("final.csv")).to_csv(
        os.path.join(dirpath, "final.csv"), index=False)
    logdir = os.path.join(dirpath, "logs")
    os.makedirs(logdir)
    for p in pids:
        for cond in CONDITIONS:
            ev = [{"t": 0, "event": "session_start", "participant": p, "condition": cond,
                   "session_index": 1}]
            t = 2.0
            for turn in range(int(rng.integers(3, 6))):
                t += 4
                ev.append({"t": t, "event": "user_utterance", "text": "...", "turn": turn + 1})
                ev.append({"t": t + 3.5, "event": "response_latency",
                           "seconds": float(rng.normal(4.5, 0.6))})
                tag = rng.choice(["HAPPY", "NEUTRAL", "APOLOGETIC", "PLAYFUL"])
                ev.append({"t": t + 3.6, "event": "reply_tag", "tag": tag})
                t += 5
            ev.append({"t": t, "event": "session_end", "duration_s": t})
            with open(os.path.join(logdir, f"{p}_{cond}_demo.jsonl"), "w") as f:
                f.write("\n".join(json.dumps(e) for e in ev) + "\n")
    return dirpath, logdir


# ---------------------------------------------------------------- main analysis

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", default=os.path.join(STUDY, "data"))
    ap.add_argument("--log-dir", default=os.path.join(ROOT, "advanced_topics_HRI_assignment", "logs"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--exclude", default="", help="Comma-separated participant IDs to drop")
    ap.add_argument("--demo", action="store_true", help="Run on simulated data")
    ap.add_argument("--label", default=None,
                    help="Data label shown in the summary title and figure captions, "
                         "e.g. for the LLM-agent simulation")
    args = ap.parse_args()

    note = args.label
    if args.demo:
        tmp = tempfile.mkdtemp(prefix="hri_demo_")
        args.data_dir, args.log_dir = make_demo(tmp)
        args.out = args.out or os.path.join(ROOT, "analysis", "results_demo")
        note = "SIMULATED DATA (pipeline test, not study results)."
    out = args.out or os.path.join(ROOT, "analysis", "results")
    os.makedirs(out, exist_ok=True)

    sched = load_schedule()
    excluded = {p.strip().upper() for p in args.exclude.split(",") if p.strip()}
    post_path = os.path.join(args.data_dir, "post.csv")
    if not os.path.exists(post_path):
        sys.exit(f"No questionnaire data yet: put the exports in {args.data_dir} as pre.csv, "
                 "post.csv, final.csv (see study/questionnaires.md), or run with --demo.")
    post = load_table(post_path, "post.csv")
    pre_path = os.path.join(args.data_dir, "pre.csv")
    final_path = os.path.join(args.data_dir, "final.csv")
    pre = load_table(pre_path, "pre.csv") if os.path.exists(pre_path) else None
    final = load_table(final_path, "final.csv") if os.path.exists(final_path) else None

    unknown = set(post["participant"]) - set(sched.index)
    if unknown:
        sys.exit(f"Participants not in counterbalancing.csv: {sorted(unknown)}")
    post = post[~post["participant"].isin(excluded)].copy()

    # session number -> condition/card from the schedule (never typed by hand)
    post["condition"] = [sched.loc[p, f"session{int(s)}_condition"] for p, s in zip(post.participant, post.session)]
    post["card"] = [sched.loc[p, f"session{int(s)}_card"] for p, s in zip(post.participant, post.session)]
    post["order"] = ["baseline first" if sched.loc[p, "session1_condition"] == "baseline"
                     else "improved first" for p in post.participant]
    dup = post.duplicated(["participant", "condition"], keep="last")
    if dup.any():
        print(f"  warning: duplicate questionnaires, keeping the last: "
              f"{sorted(post.loc[dup, 'participant'])}")
        post = post[~dup]

    for c in REVERSED:
        post[c] = 6 - post[c]
    for scale, items in GODSPEED.items():
        post[scale] = post[items].mean(axis=1)

    complete = post.groupby("participant")["condition"].nunique()
    complete = sorted(complete[complete == 2].index)
    post_c = post[post.participant.isin(complete)]
    n = len(complete)
    if n == 0:
        sys.exit("No participant has questionnaires for both conditions yet.")

    title_suffix = " — SIMULATED DATA (pipeline test)" if args.demo else ""
    if args.label and not args.demo:
        title_suffix = f" — {args.label}"
    lines = ["# Results" + title_suffix, ""]
    lines.append(f"Participants with both sessions: **N = {n}**"
                 + (f" (excluded: {', '.join(sorted(excluded))})" if excluded else ""))
    order_counts = post_c.drop_duplicates("participant")["order"].value_counts()
    lines.append("Order: " + ", ".join(f"{k}: {v}" for k, v in order_counts.items()))
    lines.append("")

    # ---- background
    if pre is not None:
        pre_c = pre[pre.participant.isin(complete)].copy()
        lines += ["## Participants", ""]
        if len(pre_c):
            lines.append(f"Age: M = {fmt(pre_c.age.mean(), 1)}, SD = {fmt(pre_c.age.std(), 1)}, "
                         f"range {fmt(pre_c.age.min(), 0)}–{fmt(pre_c.age.max(), 0)}.  "
                         "Gender: " + ", ".join(f"{k} {v}" for k, v in pre_c.gender.value_counts().items()) + ".")
            bg = []
            for col, label in [("english_comfort", "Comfort with English"),
                               ("ai_chatbot_use", "AI chatbot use"),
                               ("voice_assistant_use", "Voice assistant use"),
                               ("robot_experience", "Experience with robots"),
                               ("programming_experience", "Programming experience")]:
                bg.append({"Item (1–5)": label, "Median": fmt(pre_c[col].median(), 1),
                           "M": fmt(pre_c[col].mean()), "SD": fmt(pre_c[col].std())})
            lines += ["", md_table(pd.DataFrame(bg)), ""]
            for i in NARS_REVERSED:
                pre_c[f"nars_{i}"] = 6 - pre_c[f"nars_{i}"]
            nars_rows = []
            for name, items in NARS.items():
                cols = [f"nars_{i}" for i in items]
                score = pre_c[cols].mean(axis=1)
                pre_c[name] = score
                nars_rows.append({"NARS subscale (1–5, higher = more negative)": name,
                                  "M": fmt(score.mean()), "SD": fmt(score.std()),
                                  "Median": fmt(score.median()),
                                  "α": fmt(cronbach_alpha(pre_c[cols]))})
            pre_c["NARS total"] = pre_c[[f"nars_{i}" for i in range(1, 15)]].mean(axis=1)
            nars_rows.append({"NARS subscale (1–5, higher = more negative)": "Total",
                              "M": fmt(pre_c["NARS total"].mean()), "SD": fmt(pre_c["NARS total"].std()),
                              "Median": fmt(pre_c["NARS total"].median()),
                              "α": fmt(cronbach_alpha(pre_c[[f"nars_{i}" for i in range(1, 15)]]))})
            lines += [md_table(pd.DataFrame(nars_rows)), ""]
            pre_c.to_csv(os.path.join(out, "participants.csv"), index=False)

    # ---- Godspeed
    lines += ["## Godspeed", "",
              "Scale score = mean of items (1–5). Perceived Safety items *Calm–Agitated* and "
              "*Still–Surprised* reverse-coded. Wilcoxon signed-rank test (improved vs baseline), "
              "effect size = matched-pairs rank-biserial r (positive = higher in improved), "
              "p Holm-corrected across the five scales.", ""]
    wides, desc_rows, test_rows = {}, [], []
    for scale, items in GODSPEED.items():
        wide = post_c.pivot(index="participant", columns="condition", values=scale)[CONDITIONS]
        wides[scale] = wide
        for cond in CONDITIONS:
            sub = post_c[post_c.condition == cond]
            desc_rows.append({"Scale": scale, "Condition": COND_LABEL[cond],
                              "M": fmt(sub[scale].mean()), "SD": fmt(sub[scale].std()),
                              "Median": fmt(sub[scale].median()),
                              "Mode (items)": mode_of(sub[items].values.ravel()),
                              "α": fmt(cronbach_alpha(sub[items]))})
        W, p, r, nz = wilcoxon(wide["improved"], wide["baseline"])
        test_rows.append({"Scale": scale, "Median diff": fmt((wide["improved"] - wide["baseline"]).median()),
                          "W": fmt(W, 1), "n≠0": nz, "p": p, "r_rb": fmt(r)})
    adj = holm([t["p"] for t in test_rows])
    for t, pa in zip(test_rows, adj):
        t["p (Holm)"] = fmt_p(pa)
        t["p"] = fmt_p(t["p"])
    lines += ["### Descriptives", "", md_table(pd.DataFrame(desc_rows)), "",
              "### Paired tests", "", md_table(pd.DataFrame(test_rows)), ""]
    pd.DataFrame(desc_rows).to_csv(os.path.join(out, "godspeed_descriptives.csv"), index=False)
    pd.DataFrame(test_rows).to_csv(os.path.join(out, "godspeed_tests.csv"), index=False)

    # ---- order / period effects
    ord_rows = []
    for scale in GODSPEED:
        wide = wides[scale]
        diff = (wide["improved"] - wide["baseline"]).round(9)
        orders = post_c.drop_duplicates("participant").set_index("participant")["order"]
        g1 = diff[orders.reindex(diff.index) == "baseline first"]
        g2 = diff[orders.reindex(diff.index) == "improved first"]
        if len(g1) >= 2 and len(g2) >= 2:
            U, pU = stats.mannwhitneyu(g1, g2, alternative="two-sided")
        else:
            U, pU = np.nan, np.nan
        per = post_c.pivot(index="participant", columns="session", values=scale)
        if 1 in per and 2 in per:
            _, pP, rP, _ = wilcoxon(per[2], per[1])
        else:
            pP, rP = np.nan, np.nan
        ord_rows.append({"Scale": scale,
                         "Median diff, baseline first": fmt(g1.median()),
                         "Median diff, improved first": fmt(g2.median()),
                         "Order effect p (Mann–Whitney)": fmt_p(pU),
                         "Session 2 vs 1 p": fmt_p(pP), "Session 2 vs 1 r_rb": fmt(rP)})
    lines += ["### Order and period checks", "",
              "If the improved − baseline difference depends on which came first, or if "
              "session 2 is rated differently regardless of condition, part of the effect "
              "may be order/novelty rather than the faces.", "",
              md_table(pd.DataFrame(ord_rows)), ""]

    # ---- manipulation check + task items
    single_wides, single_rows = {}, []
    for label, col in SINGLE_ITEMS.items():
        wide = post_c.pivot(index="participant", columns="condition", values=col)[CONDITIONS]
        single_wides[label] = wide
        W, p, r, nz = wilcoxon(wide["improved"], wide["baseline"])
        single_rows.append({"Item (1–5 agree)": label,
                            "Baseline M (SD)": f"{fmt(wide.baseline.mean())} ({fmt(wide.baseline.std())})",
                            "Improved M (SD)": f"{fmt(wide.improved.mean())} ({fmt(wide.improved.std())})",
                            "Mode B / I": f"{mode_of(wide.baseline)} / {mode_of(wide.improved)}",
                            "p": fmt_p(p), "r_rb": fmt(r)})
    lines += ["## Manipulation check and task items", "",
              md_table(pd.DataFrame(single_rows)), ""]

    # ---- final questions
    if final is not None:
        fin = final[final.participant.isin(complete)].copy()
        def pref_cond(row):
            v = str(row["preferred"]).strip().lower()
            if v in ("1", "2"):
                return sched.loc[row["participant"], f"session{v}_condition"]
            return "none"
        fin["preferred_condition"] = fin.apply(pref_cond, axis=1)
        counts = fin["preferred_condition"].value_counts()
        k_imp, k_base = counts.get("improved", 0), counts.get("baseline", 0)
        bt = stats.binomtest(k_imp, k_imp + k_base, 0.5) if k_imp + k_base else None
        noticed = fin["noticed_difference"].str.lower().str.startswith("y").sum()
        lines += ["## Preference", "",
                  f"Preferred improved: {k_imp}, baseline: {k_base}, no preference: "
                  f"{counts.get('none', 0)}" + (f" (binomial test vs 50/50 among those with a "
                                                  f"preference: p = {fmt_p(bt.pvalue)})" if bt else "") + ".  ",
                  f"Noticed a difference between the conversations: {noticed} of {len(fin)}.", ""]
        texts = fin[["participant", "preferred_condition", "preferred_why", "difference_description",
                     "comments"]]
        texts.to_csv(os.path.join(out, "open_answers.csv"), index=False)
        lines += ["Open answers are in `open_answers.csv` (use them for the discussion, "
                  "and quote them anonymously).", ""]

    # ---- logs
    logs, dropped = load_logs(args.log_dir, set(complete))
    if not logs.empty:
        logs.to_csv(os.path.join(out, "log_sessions.csv"), index=False)
        log_rows = []
        for cond in CONDITIONS:
            sub = logs[logs.condition == cond]
            if sub.empty:
                continue
            tagged = sub.tagged_replies.sum() / max(1, sub.robot_replies.sum())
            tags = Counter()
            for d in sub.tag_counts:
                tags.update(d)
            log_rows.append({
                "Condition": COND_LABEL[cond], "Sessions": len(sub),
                "Duration s, median": fmt(sub.duration_s.median(), 1),
                "User turns, median": fmt(sub.user_turns.median(), 1),
                "Response latency s, median": fmt(sub.median_latency_s.median(), 2),
                "Replies with tag": f"{tagged:.0%}",
                "Tag mix": ", ".join(f"{k} {v}" for k, v in tags.most_common()),
                "LLM errors": int(sub.llm_errors.sum()),
            })
        lines += ["## Interaction logs", "",
                  "One session per participant × condition (the last one with a conversation"
                  + (f"; {dropped} restarted sessions ignored" if dropped else "") + "). "
                  "Latency = from the end of the participant's speech to the robot's first "
                  "sentence being queued for speech (includes the 3 s silence timeout). "
                  "The tag mix should be similar in both conditions: the LLM tags in both, "
                  "only the improved face shows it.", "",
                  md_table(pd.DataFrame(log_rows)), ""]
    else:
        lines += ["## Interaction logs", "", f"No logs found in `{args.log_dir}`.", ""]

    # ---- figures
    paired_panels(wides, os.path.join(out, "fig_godspeed_paired.png"),
                  "Godspeed scores per participant, baseline vs improved", note)
    paired_panels(wides, os.path.join(out, "fig_godspeed_paired_report.png"),
                  None, note, for_report=True)
    difference_plot(wides, os.path.join(out, "fig_godspeed_differences.png"),
                    "Within-participant difference per Godspeed scale", note)
    paired_panels(single_wides, os.path.join(out, "fig_checks_paired.png"),
                  "Manipulation check and task items", note)
    lines += ["## Figures", "",
              "- `fig_godspeed_paired.png`: each participant's two scores per scale",
              "- `fig_godspeed_paired_report.png`: the same without title, larger text, "
              "for the report at full width",
              "- `fig_godspeed_differences.png`: improved − baseline per participant",
              "- `fig_checks_paired.png`: manipulation check and task items", ""]

    with open(os.path.join(out, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Done: {os.path.join(out, 'summary.md')}")


if __name__ == "__main__":
    main()
