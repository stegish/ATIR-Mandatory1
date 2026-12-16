#!/usr/bin/env python3
"""
Per-session event log for the user study.

Every interaction session (one participant x one condition) is written to its own
JSON Lines file under logs/, one event per line, so the objective measures in the
report (response latency, number of turns, time to a confirmed order, expression-tag
compliance) can be computed afterwards by analysis/summarize_logs.py.

Logs contain participants' transcribed speech: they are personal data and are kept
out of git (see .gitignore). Only aggregated numbers go into the report.
"""
import json
import os
import threading
import time
from datetime import datetime
from typing import Any, Dict, Optional


class SessionLogger:
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)
        self._lock = threading.Lock()
        self._file = None
        self.session_id: Optional[str] = None
        self.session_start: Optional[float] = None
        self.meta: Dict[str, Any] = {}
        # Running counters, summarised in the session_end event.
        self._turns = 0
        self._tagged_replies = 0
        self._untagged_replies = 0
        self._tag_counts: Dict[str, int] = {}
        self._first_order_confirmed_at: Optional[float] = None
        self._latencies = []

    # ---------- session lifecycle ----------

    def start_session(self, participant: str, condition: str, **extra):
        """Close any open session and start a new log file."""
        self.end_session(reason="new_session")
        with self._lock:
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            self.session_id = f"{participant}_{condition}_{stamp}"
            path = os.path.join(self.log_dir, f"{self.session_id}.jsonl")
            self._file = open(path, "a", encoding="utf-8")
            self.session_start = time.monotonic()
            self.meta = {"participant": participant, "condition": condition, **extra}
            self._turns = 0
            self._tagged_replies = 0
            self._untagged_replies = 0
            self._tag_counts = {}
            self._first_order_confirmed_at = None
            self._latencies = []
        self.log("session_start", **self.meta)
        print(f"📒 Logging session {self.session_id} -> {path}")

    def end_session(self, reason: str = "end"):
        if self._file is None:
            return
        summary = {
            "reason": reason,
            "duration_s": self._elapsed(),
            "user_turns": self._turns,
            "replies_with_tag": self._tagged_replies,
            "replies_without_tag": self._untagged_replies,
            "tag_counts": dict(self._tag_counts),
            "time_to_order_confirmed_s": self._first_order_confirmed_at,
            "mean_response_latency_s": (
                sum(self._latencies) / len(self._latencies) if self._latencies else None
            ),
        }
        self.log("session_end", **summary)
        with self._lock:
            self._file.close()
            self._file = None
            self.session_id = None

    # ---------- events ----------

    def _elapsed(self) -> Optional[float]:
        if self.session_start is None:
            return None
        return round(time.monotonic() - self.session_start, 3)

    def log(self, event: str, **data):
        with self._lock:
            if self._file is None:
                return
            record = {
                "t": self._elapsed(),
                "wall": datetime.now().isoformat(timespec="milliseconds"),
                "event": event,
                **data,
            }
            self._file.write(json.dumps(record, ensure_ascii=False) + "\n")
            self._file.flush()

    def user_turn(self, text: str, **data):
        self._turns += 1
        self.log("user_utterance", text=text, turn=self._turns, **data)

    def reply_tag(self, tag: Optional[str]):
        """Record which expression tag (if any) led the reply."""
        if tag:
            self._tagged_replies += 1
            self._tag_counts[tag] = self._tag_counts.get(tag, 0) + 1
            if tag == "PLAYFUL" and self._first_order_confirmed_at is None:
                # The prompt reserves [PLAYFUL] for the order-confirmation line.
                self._first_order_confirmed_at = self._elapsed()
        else:
            self._untagged_replies += 1
        self.log("reply_tag", tag=tag)

    def late_tag(self, tag: str):
        """A known tag that appeared mid-reply instead of first (logged separately)."""
        if tag == "PLAYFUL" and self._first_order_confirmed_at is None:
            self._first_order_confirmed_at = self._elapsed()
        self.log("late_tag", tag=tag)

    def response_latency(self, seconds: float, **data):
        self._latencies.append(seconds)
        self.log("response_latency", seconds=round(seconds, 3), **data)
