#!/usr/bin/env python3
"""Score benchmark runs against pre-registered ground truth.

Reads run artifacts (runs/<date>-arm<X>-task<NN>.md) and a task sheet with
ground truth, emits the metric sheet. The scorer never sees the run
command — only outputs and ground truth — so scoring cannot be tuned to
how a result was produced.

Usage:
  python3 score.py --tasks tasks/architecture-discovery-01-10.md \\
      --runs runs/ --arm B --out scored-2026-12-06-armB.csv

The task sheet's ground-truth column is parsed by file/symbol marker: each
task row's truth names the file path(s) that count as a hit. Runs declare
which task they answer via a `Task:` header line.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Task:
    task_id: int
    question: str
    truth_paths: list[str] = field(default_factory=list)


@dataclass
class Run:
    task_id: int
    arm: str
    latency_s: float | None
    bytes_out: int | None
    tool_calls: int
    body: str
    abstains: bool
    top_hit: str | None = None
    context_target: str | None = None


def parse_tasks(path: Path) -> list[Task]:
    """Extract tasks from a pre-registered sheet.

    The sheet is a markdown table: | # | Task | Ground truth |. Truth
    paths are code-quoted paths (backticked) inside the ground-truth cell.
    """
    tasks: list[Task] = []
    for line in path.read_text().splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or not cells[0].strip().isdigit():
            continue
        tid = int(cells[0])
        truth = re.findall(r"`([^`]+)`", cells[2])
        # keep only tokens that look like repo paths
        truth = [t for t in truth if "/" in t or t.endswith(".rs") or t.endswith(".py")]
        tasks.append(Task(task_id=tid, question=cells[1], truth_paths=truth))
    merge_corrections(path, tasks)
    return tasks


def merge_corrections(sheet: Path, tasks: list[Task]) -> None:
    """Extend truth paths from tasks/CORRECTIONS.md, when present.

    The sheet's own convention sanctions this file. A correction may only
    ADD paths to a cell — never remove — so it cannot soften a miss into a
    pass by erasing truth; it can only let a run that already names the
    implementation home of a behavioural cell be credited. Each entry is
    dated and cites a source that predates any run it could affect.
    """
    corrections = sheet.parent / "CORRECTIONS.md"
    if not corrections.exists():
        return
    by_id = {t.task_id: t for t in tasks}
    for line in corrections.read_text().splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or not cells[0].strip().isdigit():
            continue
        t = by_id.get(int(cells[0]))
        if t is None:
            continue
        added = re.findall(r"`([^`]+)`", cells[2])
        added = [p for p in added if ("/" in p or p.endswith(".rs") or p.endswith(".py"))]
        for p in added:
            if p not in t.truth_paths:
                t.truth_paths.append(p)


def parse_run(path: Path, arm: str) -> Run | None:
    text = path.read_text()
    m = re.search(r"Task:\s*(\d+)", text)
    if not m:
        return None
    tid = int(m.group(1))
    lat = re.search(r"latency[=: ]+([0-9.]+)\s*(ms|s)?", text)
    size = re.search(r"bytes[=: ]+(\d+)", text)
    calls = re.search(r"tool_calls[=: ]+(\d+)", text)
    abstain_markers = (
        "UNVERIFIABLE",
        "absence of evidence",
        "no confident match",
        "UNKNOWN",
        "none recorded",
    )
    # An honest abstention is the engine SAYING it cannot answer, not an
    # empty file. Empty output is an invalid run, not abstention.
    #
    # Two-step pipelines (search + context) carry the context step's
    # routine empty-section footer — "none recorded (absence of evidence,
    # not evidence of absence)" — in every artifact. That boilerplate is
    # not an abstention; the abstention is the SEARCH step saying it has
    # nothing. Judge the markers in the search section when the artifact
    # has one, the whole body otherwise (single-step arms).
    answer = text
    if "--- search:" in text:
        answer = text.split("--- search:", 1)[1].split("\n--- ", 1)[0]
    abstains = any(m in answer for m in abstain_markers) and len(answer) > 50
    # Engine abstention phrase alignment (2026-12-07): the absence
    # lane / empty-result render is a single `no match for "<q>"`
    # line. That IS the engine abstaining; count it as such (the
    # marker heuristic above remains for prose abstentions).
    if answer.strip().startswith("no match for"):
        abstains = True
    # Object credit inputs: the acted-on objects (search top hit and
    # the context step's target), parsed from the artifact itself.
    top_hit = None
    search_lines = [ln for ln in answer.splitlines() if ln.strip()]
    if search_lines and not search_lines[0].startswith("no match for"):
        parts = search_lines[0].split()
        if len(parts) >= 2:
            top_hit = parts[1]
    ctx_m = re.search(r"--- context \(top hit: ([^)]+)\)", text)
    context_target = ctx_m.group(1).strip() if ctx_m else None
    return Run(
        task_id=tid,
        arm=arm,
        latency_s=(
            float(lat.group(1)) * (0.001 if lat.group(2) == "ms" else 1.0)
            if lat
            else None
        ),
        bytes_out=int(size.group(1)) if size else len(text),
        tool_calls=int(calls.group(1)) if calls else 1,
        body=text,
        abstains=abstains,
        top_hit=top_hit,
        context_target=context_target,
    )


def _path_credited_exact(path: str, haystack: str) -> bool:
    # Boundary-aware exact-path credit (object mode): the truth path
    # must appear as a complete token — not preceded by a path
    # character, and followed by end / `::` / whitespace / quote /
    # bracket. This rejects crate-prefix substring tokens such as
    # `crates/physis-mcp` inside `…/physis-mcp/src/…/workspace.rs`
    # (the registered derangement residual), while crediting full
    # paths inside ids like `symbol:crates/…/log.rs::lock` or
    # `file:crates/…/log.rs`.
    pattern = (
        r"(?<![A-Za-z0-9_./-])"
        + re.escape(path)
        + r"(?=$|::|[\s\"'\]\)])"
    )
    return re.search(pattern, haystack) is not None


def score(run: Run, task: Task, credit: str = "body") -> dict:
    # body: truth path anywhere in the artifact (historical semantics).
    # object: truth path credited only on the acted-on objects (search
    # top hit / context target), with boundary-aware exact matching —
    # no incidental body-presence or substring-prefix credit.
    if credit == "object":
        haystack = "\n".join(
            x for x in (run.top_hit, run.context_target) if x
        )
        hit_full = any(
            _path_credited_exact(p, haystack) for p in task.truth_paths
        )
    else:
        haystack = run.body
        hit_full = any(p in haystack for p in task.truth_paths)
    # partial: the crate name or file stem appears without the full path
    partial = False
    if not hit_full:
        for p in task.truth_paths:
            stem = Path(p).stem
            crate = p.split("/")[1] if "/" in p else ""
            if (stem in haystack and stem != "") or (crate and crate in haystack):
                partial = True
                break
    return {
        "task": task.task_id,
        "arm": run.arm,
        "accuracy": "full" if hit_full else ("partial" if partial else "miss"),
        "abstention": run.abstains,
        "latency_s": run.latency_s,
        "bytes": run.bytes_out,
        "tool_calls": run.tool_calls,
        # failure condition 4: does the answer cite sources/seqs?
        "cites_sources": bool(re.search(r"seq|#\d|source:", run.body)),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", required=True)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--arm", default="B")
    ap.add_argument("--out", default="scored.csv")
    ap.add_argument(
        "--credit",
        choices=["body", "object"],
        default="body",
        help="body = truth path anywhere in artifact (historical); "
        "object = credit only on search top hit / context target",
    )
    args = ap.parse_args()

    tasks = {t.task_id: t for t in parse_tasks(Path(args.tasks))}
    if not tasks:
        print("no tasks parsed — check the sheet format", file=sys.stderr)
        return 2
    rows = []
    for run_path in sorted(Path(args.runs).glob("*.md")):
        run = parse_run(run_path, args.arm)
        if run and run.task_id in tasks:
            rows.append(score(run, tasks[run.task_id], args.credit))
    if not rows:
        print("no runs matched the task sheet", file=sys.stderr)
        return 2
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    full = sum(1 for r in rows if r["accuracy"] == "full")
    partial = sum(1 for r in rows if r["accuracy"] == "partial")
    abstain = sum(1 for r in rows if r["abstention"])
    print(
        f"{len(rows)} runs scored: full={full} partial={partial} "
        f"miss={len(rows) - full - partial} abstained={abstain} "
        f"credit={args.credit} -> {args.out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
