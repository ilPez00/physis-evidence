#!/usr/bin/env python3
"""Temp-0 determinism probe (plan S6): same saved A packets asked
twice at temperature 0 with fixed seed on a local controllable
serving. Metric: self-agreement A1==A2 (determinism), not vs the
big-pickle originals (different model)."""
import json, urllib.request
from pathlib import Path

BASE = Path.home() / "dev/physis-evidence/benchmark/runs-modelside-2026-12-07/packets"
PROMPT = """You are given a context packet retrieved for a question about a codebase world model.

Question: {q}

Packet:
{packet}

Which single identifier in the packet (exactly as printed) names the object that best answers the question? Reply with ONLY that identifier, nothing else."""

QUESTIONS = {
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

def ask(q, packet):
    payload = {
        "model": "qwen2.5:1.5b-instruct",
        "prompt": PROMPT.format(q=q, packet=packet),
        "stream": False,
        "options": {"temperature": 0.0, "seed": 42},
    }
    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["response"].strip()

for task in (2, 3, 4, 5, 6, 7, 8, 9, 10):
    packet = (BASE / f"task{task}-A.txt").read_text()
    a1 = ask(QUESTIONS[task], packet)
    a2 = ask(QUESTIONS[task], packet)
    print(f"task{task}: A1={a1!r} A2={a2!r} {'SAME' if a1 == a2 else 'DIFF'}", flush=True)
print("PROBE_DONE")
