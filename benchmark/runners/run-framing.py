#!/usr/bin/env python3
"""Framing-invariance runner (pre-registered 2026-12-07).

For each task/formulation pair: physis search -> physis context on
the top hit (top-hit presence gates the context step; abstention
markers in snippets never do). Artifacts mirror the C5 format so
score.py parses them unchanged. The runner reads questions only,
never the ground-truth sheet.

Usage (host holding world + ollama):
  PHYSIS_EMBEDDER=ollama PHYSIS_EMBED_MODEL=mxbai-embed-large \
  python3 run-framing.py --binary ~/ff-bench/main5/physis \
      --world ~/armc-world4 --formulations formulations.json \
      --outdir runs-framing-2026-12-07
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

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
    ap.add_argument("--formulations", required=True)
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()

    questions: dict[str, dict[str, str]] = json.loads(
        Path(args.formulations).read_text()
    )
    outdir = Path(args.outdir)
    summary = []

    for tid in sorted(questions, key=int):
        for fk in sorted(questions[tid]):
            question = questions[tid][fk]
            fdir = outdir / fk
            fdir.mkdir(parents=True, exist_ok=True)
            arm_name = f"C5{fk}"
            started = time.time()
            try:
                _, search_out = run_cmd(
                    [args.binary, "search", question, "--path", args.world, "--limit", "20"]
                )
            except subprocess.TimeoutExpired:
                body = (
                    f"Task: {tid}\narm: {arm_name} (mxbai-embed-large, world armc-world4 --content, warm)\n"
                    f"INVALID: search timed out after {TIMEOUT_S}s\n"
                )
                (fdir / f"2026-12-07-arm{arm_name}-task{tid}-INVALID.md").write_text(body)
                summary.append((tid, fk, "INVALID"))
                continue

            lines = [ln for ln in search_out.strip().splitlines() if ln.strip()]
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
            if len(sections) == 1:
                sections.append("--- context: skipped (search returned no hits)")

            latency_ms = int((time.time() - started) * 1000)
            nbytes = len(search_out.encode()) + len(context_out.encode())
            artifact = (
                f"Task: {tid}\n"
                f"arm: {arm_name} (mxbai-embed-large, world armc-world4 --content, warm)\n"
                f"latency: {latency_ms}ms\n"
                f"bytes: {nbytes}\n"
                f"tool_calls: {tool_calls} ({'search + context' if tool_calls == 2 else 'search only'})\n"
                f"--- search:\n{sections[0]}\n"
                + "\n".join(sections[1:])
                + "\n"
            )
            path = fdir / f"2026-12-07-arm{arm_name}-task{tid}.md"
            path.write_text(artifact)
            summary.append((tid, fk, top_hit))
            print(f"task {tid} {fk}: top={top_hit} {latency_ms}ms", flush=True)

    print("SUMMARY", summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
