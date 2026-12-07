#!/usr/bin/env python3
"""Model-side rename-invariance bench (prereg 2026-12-07-model-side).

For tasks 2-10 (F0 questions): compile packets under A (named),
B (PHYSIS_OPAQUE=1), C (PHYSIS_OPAQUE=derange42); ask one fixed
LLM per packet for the single best identifier; map choices back
and compare. Writes packets + transcripts to the outdir.
"""

from __future__ import annotations

import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from analyze_deriv import handle_of, universe  # noqa: E402

# F0 questions, verbatim from runners/run-joint.py TASKS (2-10).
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

OPENCODE = Path.home() / ".opencode" / "bin" / "opencode"
MODEL = "opencode/big-pickle"
PROMPT = """You are given a context packet retrieved for a question about a codebase world model.
QUESTION: {q}
PACKET:
{packet}
Which single identifier in the packet (exactly as printed) names the object that best answers the question? Reply with ONLY that identifier, nothing else."""


def compile_packet(binary: str, world: str, q: str, env_extra: dict) -> str:
    env = {k: v for k, v in os.environ.items()
           if k not in ("PHYSIS_EMBEDDER", "PHYSIS_EMBED_MODEL", "PHYSIS_OPAQUE")}
    env["PHYSIS_ABSENCE_LANE"] = "off"
    env.update(env_extra)
    out = subprocess.run(
        [binary, "compile", q, "--path", world, "--budget", "800", "--json"],
        capture_output=True, text=True, timeout=300, env=env,
    )
    return json.loads(out.stdout)["assembled"]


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


def main() -> int:
    binary, world, outdir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    (outdir / "packets").mkdir(parents=True, exist_ok=True)
    ids = universe(binary, world)
    inv_a = {handle_of(i, ""): i for i in ids}
    inv_c = {handle_of(i, "derange42"): i for i in ids}
    rng = random.Random(42)
    groups: dict[str, list[str]] = {}
    for h, o in inv_c.items():
        groups.setdefault(o.split(":", 1)[0], []).append(h)
    inv_c_wrong = dict(inv_c)
    for handles in groups.values():
        values = [inv_c[h] for h in handles]
        rng.shuffle(values)
        for h, v in zip(handles, values):
            inv_c_wrong[h] = v

    def map_choice(choice: str | None, inverse: dict) -> str | None:
        if choice is None:
            return None
        return inverse.get(choice, choice)

    conditions = {
        "A": ({}, lambda c: c),
        "B": ({"PHYSIS_OPAQUE": "1"}, lambda c: map_choice(c, inv_a)),
        "C": ({"PHYSIS_OPAQUE": "derange42"}, lambda c: map_choice(c, inv_c)),
        "Ccontrol": ({"PHYSIS_OPAQUE": "derange42"},
                     lambda c: map_choice(c, inv_c_wrong)),
    }
    transcript = []
    choices: dict[str, dict[int, str | None]] = {k: {} for k in conditions}
    for tid in range(2, 11):
        q = TASKS[tid]
        packets = {}
        for label in ("A", "B", "C"):
            env_extra = conditions[label][0]
            packet = compile_packet(binary, world, q, env_extra)
            packets[label] = packet
            (outdir / "packets" / f"task{tid}-{label}.txt").write_text(packet)
        raw: dict[str, str | None] = {}
        for label in ("A", "B", "C"):
            t0 = time.time()
            try:
                reply = ask_llm(PROMPT.format(q=q, packet=packets[label]))
                choice = extract_id(reply)
            except subprocess.TimeoutExpired:
                reply, choice = "TIMEOUT", None
            raw[label] = choice
            transcript.append({
                "task": tid, "condition": label, "choice_raw": choice,
                "secs": round(time.time() - t0, 1), "reply_tail": reply[-300:],
            })
            print(f"task {tid} {label}: {choice}", flush=True)
        choices["A"][tid] = raw["A"]
        choices["B"][tid] = conditions["B"][1](raw["B"])
        choices["C"][tid] = conditions["C"][1](raw["C"])
        choices["Ccontrol"][tid] = conditions["Ccontrol"][1](raw["C"])
    (outdir / "transcripts.json").write_text(json.dumps(transcript, indent=1))
    agree = {k: 0 for k in ("B", "C", "Ccontrol")}
    for tid in range(2, 11):
        a = choices["A"][tid]
        for k in agree:
            agree[k] += a is not None and a == choices[k][tid]
        print(f"task {tid}: A={a} B={'SAME' if a == choices['B'][tid] else 'DIFF'} "
              f"C={'SAME' if a == choices['C'][tid] else 'DIFF'} "
              f"ctrl={'SAME' if a == choices['Ccontrol'][tid] else 'DIFF'}")
    print(f"agreement B: {agree['B']}/9  C-true: {agree['C']}/9  "
          f"control: {agree['Ccontrol']}/9  (universe={len(ids)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
