#!/usr/bin/env python3
"""Arm D runner: semantic mapper (joint top hit) -> physis compile
on the gortex-fed world (armc-world5), per task.

Reuses the joint run's search sections verbatim (the mapper output);
the context step is `physis compile --focus <mapper top id>` against
the merged world. Artifacts mirror prior arms so score.py parses
them unchanged. Questions/IDs only — never truth.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from pathlib import Path

TIMEOUT_S = 300
ARM_LINE = "F (structure-first mapper + gortex-fed world5 compile)"


def run_cmd(argv: list[str]) -> tuple[int, str]:
    proc = subprocess.run(
        argv, capture_output=True, text=True, timeout=TIMEOUT_S
    )
    return proc.returncode, proc.stdout


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--binary", required=True)
    ap.add_argument("--world", required=True)
    ap.add_argument("--joint-dir", required=True, help="arm D artifacts dir (search sections reused)")
    ap.add_argument("--formulations", required=True, help="framing formulations.json (F0 questions)")
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    import json as _json

    questions = _json.loads(Path(args.formulations).read_text())
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    summary = []
    for tid in range(2, 11):
        joint = Path(args.joint_dir) / f"2026-12-07-armD-task{tid}.md"
        text = joint.read_text()
        search_section = text.split("--- search:\n", 1)[1].split("\n--- ", 1)[0]
        lat_m = re.search(r"latency[=: ]+([0-9.]+)", text)
        search_ms = float(lat_m.group(1)) if lat_m else 0.0
        lines = [ln for ln in search_section.strip().splitlines() if ln.strip()]
        hits = []
        for ln in lines:
            if ln.startswith("no match for"):
                continue
            parts = ln.split()
            if len(parts) >= 2:
                hits.append(parts[1])
        def kind_rank(h):
            return {"file": 0, "package": 1, "module": 2, "symbol": 3, "test": 4}.get(h.split(":", 1)[0], 5)
        ranked = [h for _, h in sorted(enumerate(hits), key=lambda p: (kind_rank(p[1]), p[0]))]
        top_hit = ranked[0] if ranked else None
        orig_top = hits[0] if hits else None
        sections = [search_section.rstrip()]
        tool_calls = 1
        context_out = ""
        started = time.time()
        if top_hit:
            try:
                _, context_out = run_cmd(
                    [
                        args.binary,
                        "compile",
                        questions[str(tid)]["F0"],
                        "--path",
                        args.world,
                        "--focus",
                        top_hit,
                    ]
                )
            except subprocess.TimeoutExpired:
                context_out = ""
            if context_out.strip():
                tool_calls = 2
                sections.append(
                    f"--- context (top hit: {top_hit}):\n{context_out.rstrip()}"
                )
        if len(sections) == 1:
            sections.append("--- context: skipped (mapper abstained)")
        if orig_top != top_hit:
            sections.append(f"--- mapper (structure-first): {orig_top} -> {top_hit}")
        latency_ms = int(search_ms + (time.time() - started) * 1000)
        nbytes = len(search_section.encode()) + len(context_out.encode())
        artifact = (
            f"Task: {tid}\n"
            f"arm: {ARM_LINE}\n"
            f"latency: {latency_ms}ms\n"
            f"bytes: {nbytes}\n"
            f"tool_calls: {tool_calls} ({'search + compile' if tool_calls == 2 else 'search only'})\n"
            f"--- search:\n{sections[0]}\n"
            + "\n".join(sections[1:])
            + "\n"
        )
        (outdir / f"2026-12-08-armF-task{tid}.md").write_text(artifact)
        summary.append((tid, top_hit, tool_calls))
        print(f"task {tid}: focus={top_hit} calls={tool_calls}", flush=True)
    print("SUMMARY", summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
