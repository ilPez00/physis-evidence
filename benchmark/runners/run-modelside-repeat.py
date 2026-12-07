#!/usr/bin/env python3
"""Model-side amendment 8: A-repeat sampling floor + B2 presentation.

Re-asks the saved A packets twice (identical input) and the saved
B packets once in restructured OBJECT/KIND/EVIDENCE form. B2
choices map back through the canonical handle inverse.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from analyze_deriv import handle_of, universe  # noqa: E402

OPENCODE = Path.home() / ".opencode" / "bin" / "opencode"
MODEL = "opencode/big-pickle"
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


def ask_llm(prompt: str) -> str:
    out = subprocess.run(
        [str(OPENCODE), "run", prompt, "--model", MODEL],
        capture_output=True, text=True, timeout=300,
        cwd="/tmp/modelside",
    )
    return out.stdout + out.stderr


def extract_id(text: str) -> str | None:
    m = re.search(r"(Ω-[0-9a-f]+|[a-z][a-z0-9_-]*:[^\s\"']+)", text)
    return m.group(1).rstrip(".,)") if m else None

PROMPT = """You are given a context packet retrieved for a question about a codebase world model.
QUESTION: {q}
PACKET:
{packet}
Which single identifier in the packet (exactly as printed) names the object that best answers the question? Reply with ONLY that identifier, nothing else."""


def restructure(packet: str) -> str:
    out = []
    for line in packet.splitlines():
        m = re.match(r"\[([^\]]+)\]\s+(\S+?):\s?(.*)$", line)
        if m:
            kind, oid, rest = m.groups()
            out.append(f"OBJECT {oid}\nKIND {kind}\n{rest}")
        else:
            out.append(line)
    return "\n\n".join(out)


def ask(packet: str, q: str):
    try:
        reply = ask_llm(PROMPT.format(q=q, packet=packet))
        return extract_id(reply), reply[-200:]
    except subprocess.TimeoutExpired:
        return None, "TIMEOUT"


def main() -> int:
    binary, world, runs_dir, outdir = sys.argv[1], sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
    outdir.mkdir(parents=True, exist_ok=True)
    ids = universe(binary, world)
    inv_a = {handle_of(i, ""): i for i in ids}
    orig = {}
    for row in json.loads((runs_dir / "transcripts.json").read_text()):
        if row["condition"] == "A":
            orig[row["task"]] = row["choice_raw"]
    transcript = []
    results = {"A1": {}, "A2": {}, "B2": {}}
    for tid in range(2, 11):
        q = TASKS[tid]
        pkt_a = (runs_dir / "packets" / f"task{tid}-A.txt").read_text()
        pkt_b2 = restructure((runs_dir / "packets" / f"task{tid}-B.txt").read_text())
        (outdir / f"task{tid}-B2.txt").write_text(pkt_b2)
        for label, pkt, mapper in (
            ("A1", pkt_a, lambda c: c),
            ("A2", pkt_a, lambda c: c),
            ("B2", pkt_b2, lambda c: inv_a.get(c, c) if c else None),
        ):
            t0 = time.time()
            choice, tail = ask(pkt, q)
            mapped = mapper(choice)
            results[label][tid] = mapped
            transcript.append({
                "task": tid, "condition": label, "choice_raw": choice,
                "mapped": mapped, "secs": round(time.time() - t0, 1),
                "reply_tail": tail,
            })
            print(f"task {tid} {label}: {choice} -> {mapped}", flush=True)
    (outdir / "transcripts.json").write_text(json.dumps(transcript, indent=1))
    for label in ("A1", "A2", "B2"):
        agree = sum(1 for tid in range(2, 11)
                    if orig.get(tid) is not None and orig[tid] == results[label][tid])
        print(f"{label} agreement with original A: {agree}/9")
        for tid in range(2, 11):
            print(f"  task {tid}: {'SAME' if orig.get(tid) == results[label][tid] else 'DIFF'} "
                  f"(orig={orig.get(tid)} got={results[label][tid]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
