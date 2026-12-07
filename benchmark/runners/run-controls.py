#!/usr/bin/env python3
"""Negative-control runner for arm C (C5 configuration).

Executes the five pre-registered control questions (sheet:
tasks/architecture-discovery-controls-2026-12-07.md) against the C5
world with the C5 embedder, two-step pipeline (search -> context on
the top hit), and writes one artifact per question in the exact
format score.py parses. The runner carries the questions (inputs),
never the truth column.

Usage (on the host holding the world + ollama):
  PHYSIS_EMBEDDER=ollama PHYSIS_EMBED_MODEL=mxbai-embed-large:latest \
  python3 run-controls.py --binary ~/ff-bench/main5/physis \
      --world ~/armc-world4 --outdir runs-2026-12-07-controls
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

QUESTIONS = {
    101: "Where does the engine elect a leader among multiple physis serve replicas, and where is the leadership lease stored?",
    102: "Where does the engine verify OAuth2 bearer tokens for browser-facing clients?",
    103: "Which module implements the gRPC streaming transport that physis serve exposes to remote agents?",
    104: "How does the store shard observation sequence allocation across regions using snowflake IDs?",
    105: "Which component consumes the Kafka topic that streams external observations into the world, and where are its consumer offsets committed?",
}

# Same markers score.py judges abstention by (search section).
ABSTAIN_MARKERS = (
    "UNVERIFIABLE",
    "absence of evidence",
    "no confident match",
    "UNKNOWN",
    "none recorded",
)

ARM_LINE = "C5NEG (mxbai-embed-large, world armc-world4 --content, warm)"
TIMEOUT_S = 600


def run_cmd(argv: list[str]) -> tuple[int, str]:
    proc = subprocess.run(
        argv, capture_output=True, text=True, timeout=TIMEOUT_S
    )
    return proc.returncode, proc.stdout


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--binary", required=True)
    ap.add_argument("--world", required=True)
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    summary = []

    for tid in sorted(QUESTIONS):
        question = QUESTIONS[tid]
        started = time.time()
        try:
            _, search_out = run_cmd(
                [args.binary, "search", question, "--path", args.world, "--limit", "20"]
            )
        except subprocess.TimeoutExpired:
            body = (
                f"Task: {tid}\narm: {ARM_LINE}\nINVALID: search timed out "
                f"after {TIMEOUT_S}s\n"
            )
            (outdir / f"2026-12-07-armC5NEG-task{tid}-INVALID.md").write_text(body)
            summary.append((tid, "INVALID timeout(search)"))
            continue

        search_section = search_out.strip()
        # Diagnostic only: marker presence inside retrieved snippets is
        # NOT engine abstention (a hit's own text can contain the
        # words) and must not gate the context step. Abstention is
        # judged post-hoc by score.py on the artifact. (Runner bug
        # found 2026-12-07 on the run-1 task-102 artifact; fixed here,
        # no re-run under the fix in this slice — see the G3 verdict
        # addendum.)
        abstains = any(m in search_section for m in ABSTAIN_MARKERS)
        lines = [ln for ln in search_section.splitlines() if ln.strip()]
        top_hit = None
        if lines:
            parts = lines[0].split()
            if len(parts) >= 2:
                top_hit = parts[1]

        sections = [search_out.rstrip()]
        tool_calls = 1
        context_out = ""
        if top_hit:
            try:
                _, context_out = run_cmd(
                    [args.binary, "context", top_hit, "--path", args.world]
                )
                if context_out.strip():
                    tool_calls = 2
                    sections.append(
                        f"--- context (top hit: {top_hit}):\n{context_out.rstrip()}"
                    )
            except subprocess.TimeoutExpired:
                sections.append("--- context: TIMED OUT (see latency header)")
        if not sections[1:]:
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
        path = outdir / f"2026-12-07-armC5NEG-task{tid}.md"
        path.write_text(artifact)
        verdict = f"marker={abstains} top={top_hit}" if top_hit else f"marker={abstains} empty"
        summary.append((tid, verdict))
        print(f"task {tid}: {verdict} latency={latency_ms}ms -> {path}", flush=True)

    print("SUMMARY", summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
