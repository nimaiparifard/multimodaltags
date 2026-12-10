"""Durable per-job ledger for resumable CNV experiments."""

import json
import sqlite3
import traceback
from contextlib import closing, contextmanager
from datetime import datetime, timezone
from time import monotonic

from mdiv.artifacts import atomic, checksum, digest, write_json


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@contextmanager
def open_tracker(output):
    with closing(sqlite3.connect(output / "experiments.sqlite3")) as db:
        db.row_factory = sqlite3.Row
        db.executescript("""
            PRAGMA journal_mode=WAL;
            PRAGMA synchronous=FULL;
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY, label TEXT NOT NULL, protocol TEXT NOT NULL,
                status TEXT NOT NULL, result TEXT, error TEXT
            );
            CREATE TABLE IF NOT EXISTS attempts (
                job_id TEXT NOT NULL, number INTEGER NOT NULL, started TEXT NOT NULL,
                finished TEXT, status TEXT NOT NULL, error TEXT,
                PRIMARY KEY (job_id, number)
            );
        """)
        yield db


def report(db, output, coverage):
    rows = db.execute("""
        SELECT jobs.*, count(attempts.number) AS tries FROM jobs
        LEFT JOIN attempts ON attempts.job_id = jobs.id
        GROUP BY jobs.id ORDER BY jobs.label, jobs.id
    """).fetchall()
    lines = ["# CNV experiment tracker", "", "Job identities include the inputs and protocol.",
             "", "| Job | Status | Attempts | Result |", "| --- | --- | ---: | --- |"]
    for r in rows:
        result = f"[JSON]({r['result']})" if r["result"] else ""
        lines.append(f"| {r['label']} | {r['status']} | {r['tries']} | {result} |")
    lines += ["", "## Experiment coverage", "", "| ID | Coverage |", "| --- | --- |"]
    lines.extend(f"| {experiment} | {state} |" for experiment, state in sorted(coverage.items()))
    with atomic(output / "EXPERIMENT_TRACKER.md") as tmp:
        tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")


class Tracker:
    def __init__(self, db, output, coverage):
        self.db = db
        self.output = output
        self.coverage = coverage
        self.last_report = float("-inf")

    def refresh(self):
        if monotonic() - self.last_report >= 2:
            report(self.db, self.output, self.coverage)
            self.last_report = monotonic()

    def recover(self):
        with self.db:
            self.db.execute("""UPDATE attempts SET status='interrupted', finished=?
                              WHERE status='running'""", (now(),))
            self.db.execute("UPDATE jobs SET status='interrupted' WHERE status='running'")

    def run(self, label, protocol, action):
        key = digest([label, protocol])
        target = self.output / "results" / f"{key}.json"
        relative = target.relative_to(self.output).as_posix()
        serialized = json.dumps(protocol, sort_keys=True, allow_nan=False)
        previous = self.db.execute("SELECT * FROM jobs WHERE id=?", (key,)).fetchone()
        if previous is not None and (previous["label"] != label or previous["protocol"] != serialized):
            raise RuntimeError(f"Experiment identity collision: {label}")
        if target.is_file():
            saved = json.loads(target.read_text(encoding="utf-8"))
            valid = saved["identity"] == key and all(
                (self.output / name).is_file() and checksum(self.output / name) == sha
                for name, sha in saved["artifacts"].items())
            if valid:
                with self.db:
                    self.db.execute("INSERT OR REPLACE INTO jobs VALUES (?, ?, ?, 'done', ?, NULL)",
                                    (key, label, serialized, relative))
                print(f"Cached {label}", flush=True)
                return saved["metrics"]
        with self.db:
            self.db.execute("INSERT OR REPLACE INTO jobs VALUES (?, ?, ?, 'running', NULL, NULL)",
                            (key, label, serialized))
            attempt = self.db.execute(
                "SELECT coalesce(max(number), 0)+1 FROM attempts WHERE job_id=?", (key,)).fetchone()[0]
            self.db.execute("INSERT INTO attempts VALUES (?, ?, ?, NULL, 'running', NULL)", (key, attempt, now()))
        self.refresh()
        print(f"Running {label}", flush=True)
        try:
            result, artifacts = action(key)
            write_json(target, {
                "identity": key, "label": label, "protocol": protocol, "metrics": result,
                "artifacts": {p.relative_to(self.output).as_posix(): checksum(p) for p in artifacts},
            })
        except BaseException as error:
            detail = traceback.format_exc()
            state = "interrupted" if isinstance(error, KeyboardInterrupt) else "failed"
            self.finish(key, attempt, state, None, detail)
            raise
        self.finish(key, attempt, "done", relative, None)
        return result

    def finish(self, key, attempt, state, relative, error):
        with self.db:
            self.db.execute("UPDATE jobs SET status=?, result=?, error=? WHERE id=?",
                            (state, relative, error, key))
            self.db.execute("""UPDATE attempts SET finished=?, status=?, error=?
                              WHERE job_id=? AND number=?""", (now(), state, error, key, attempt))
        self.refresh()
