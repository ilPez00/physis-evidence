#!/usr/bin/env python3
"""Joint control-fix runner (tasks 2-10 + controls 101-105).

Executes the absence-lane binary from current main against the C5
world: answerable tasks (F0 wording) and negative controls in one
protocol-identical pass. Artifacts mirror preceding runs so
score.py parses them unchanged (body and object credit). Questions
only — never truth.

Usage (host holding world + ollama):
  PHYSIS_EMBEDDER=ollama PHYSIS_EMBED_MODEL=mxbai-embed-large \
  python3 run-joint.py --binary <physis> --world ~/armc-world4 \
      --outdir runs-controlfix-2026-12-07
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

TASKS = {
    2: "Where is the MCP tool `physis.subject` implemented, and what row shape does it return?",
    3: "Which component assigns observation seq numbers, and under what locking?",
    4: "Where does the TUI read corrections for the inspector pane, and why does a fresh gate world hold TWO?",
    5: "What is the exit-code contract of `physis declare` for admitted vs lane-refused declarations?",
    6: "Where is the Relate Cypher emitter and what does it emit before the node CREATEs since `48d507e52`?",
    7: "How does `physis.memory.retire` differ from `physis.memory.purge` at read time?",
    8: "Where do startup probes wait for the engine's ~60s classification, and what is the retry contract?",
    9: "What gates the admission of a `CAUSES` edge in the demo world?",
    10: "Which crate owns `ViewSpec` save/load and what does a second save produce?",
}
CONTROLS = {
    101: "Where does the engine elect a leader among multiple physis serve replicas, and where is the leadership lease stored?",
    102: "Where does the engine verify OAuth2 bearer tokens for browser-facing clients?",
    103: "Which module implements the gRPC streaming transport that physis serve exposes to remote agents?",
    104: "How does the store shard observation sequence allocation across regions using snowflake IDs?",
    105: "Which component consumes the Kafka topic that streams external observations into the world, and where are its consumer offsets committed?",
}
TIMEOUT_S = 600
ARM_LINE = "C5CJ (mxbai-embed-large, world armc-world4 --content, warm, absence-lane main)"


def run_cmd(argv: list[str]) -> tuple[int, str]:
    proc = subprocess.run(
        argv, capture_output=True, text=True, timeout=TIMEOUT_S
    )
    return proc.returncode, proc.stdout


def run_one(binary: str, world: str, outdir: Path, tid: int, question: str) -> str:
    started = time.time()
    try:
        _, search_out = run_cmd(
            [binary, "search", question, "--path", world, "--limit", "20"]
        )
    except subprocess.TimeoutExpired:
        body = (
            f"Task: {tid}\narm: {ARM_LINE}\n"
            f"INVALID: search timed out after {TIMEOUT_S}s\n"
        )
        (outdir / f"2026-12-07-armC5CJ-task{tid}-INVALID.md").write_text(body)
        return "INVALID"
    lines = [ln for ln in search_out.strip().splitlines() if ln.strip()]
    top_hit = None
    # Engine abstention renders as a single `no match for "<q>"` line
    # (absence lane / empty result): never parse that as a hit id.
    if lines and not lines[0].startswith("no match for"):
        parts = lines[0].split()
        if len(parts) >= 2:
            top_hit = parts[1]
    sections = [search_out.rstrip()]
    tool_calls = 1
    context_out = ""
    if top_hit:
        try:
            _, context_out = run_cmd(
                [binary, "context", top_hit, "--path", world]
            )
            if context_out.strip():
                tool_calls = 2
                sections.append(
                    f"--- context (top hit: {top_hit}):\n{context_out.rstrip()}"
                )
        except subprocess.TimeoutExpired:
            sections.append("--- context: TIMED OUT (see latency header)")
    if len(sections) == 1:
        sections.append("--- context: skipped (search returned no hits)")
    latency_ms = int((time.time() - started) * 1000)
    nbytes = len(search_out.encode()) + len(context_out.encode())
    artifact = (
        f"Task: {tid}\n"
        f"arm: {ARM_LINE}\n"
        f"latency: {latency_ms}ms\n"
        f"bytes: {nbytes}\n"
        f"tool_calls: {tool_calls} ({'search + context' if tool_calls == 2 else 'search only'})\n"
        f"--- search:\n{sections[0]}\n"
        + "\n".join(sections[1:])
        + "\n"
    )
    (outdir / f"2026-12-07-armC5CJ-task{tid}.md").write_text(artifact)
    return top_hit or "empty"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--binary", required=True)
    ap.add_argument("--world", required=True)
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    summary = []
    for group, questions in (("tasks", TASKS), ("controls", CONTROLS)):
        gdir = outdir / group
        gdir.mkdir(parents=True, exist_ok=True)
        for tid in sorted(questions):
            verdict = run_one(args.binary, args.world, gdir, tid, questions[tid])
            summary.append((group, tid, verdict))
            print(f"{group} task {tid}: top={verdict}", flush=True)
    print("SUMMARY", summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
