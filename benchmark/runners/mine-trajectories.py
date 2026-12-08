#!/usr/bin/env python3
"""Trajectory miner (gap spec B): frequent closed step-subsequences
over benchmark run artifacts, as candidate procedures.

Corpus mode: every runs-*/*.md artifact contributes a step
signature sequence parsed from its section headers
(`--- search:`, `--- context ...:`, ...): (section, hit-kind)
where hit-kind is the id prefix of the first hit line, or
`abstain`. Candidates: closed subsequences of length>=3 with
support>=3 distinct artifacts. Output candidates only — never
auto-applied (operator approval step per spec).

Self-test mode (--self-test): synthetic corpus with one planted
pattern; asserts the miner finds exactly it. This is the spec
gate: deterministic on a fixed corpus.

Receipts mode (--receipts DIR): loop receipts (research/loops/
*-receipt.json shape) that carry a `steps` list contribute those
step signatures verbatim. Benchmark artifacts parse to 2 sections
(search/context), below MIN_LEN, so they yield no candidates by
construction — measured 2026-12-08 (83 artifacts, 0 candidates).
Receipts are the spec-B corpus; steps are recorded at ship time.
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
from collections import defaultdict
from pathlib import Path

MIN_LEN = 3
MIN_SUPPORT = 3


def signature(text: str) -> tuple[str, ...]:
    steps = []
    parts = re.split(r"^--- ([a-z]+)[^:\n]*:\s*$", text, flags=re.M)
    # parts: [pre, name1, body1, name2, body2, ...]
    for i in range(1, len(parts) - 1, 2):
        name, body = parts[i], parts[i + 1]
        kind = "abstain"
        for line in body.splitlines():
            toks = line.split()
            if len(toks) >= 2 and ":" in toks[1] and not line.startswith("no match"):
                kind = toks[1].split(":", 1)[0]
                break
            if line.strip():
                break
        steps.append(f"{name}:{kind}")
    return tuple(steps)


def mine(seqs: list[tuple[str, ...]]) -> list[dict]:
    support: dict[tuple[str, ...], set[int]] = defaultdict(set)
    for idx, seq in enumerate(seqs):
        seen = set()
        for n in range(MIN_LEN, len(seq) + 1):
            for sub in itertools.combinations(range(len(seq)), n):
                seen.add(tuple(seq[j] for j in sub))
        for sub in seen:
            support[sub].add(idx)
    frequent = {s: runs for s, runs in support.items() if len(runs) >= MIN_SUPPORT}
    # closed: no frequent super-sequence with identical support
    out = []
    for sub, runs in frequent.items():
        closed = True
        for other, oruns in frequent.items():
            if len(other) > len(sub) and runs == oruns:
                # sub is a subsequence of other?
                it = iter(other)
                if all(any(x == y for y in it) for x in sub):
                    closed = False
                    break
        if closed:
            out.append({"steps": list(sub), "support": len(runs)})
    out.sort(key=lambda c: (-c["support"], -len(c["steps"]), c["steps"]))
    return out


def self_test() -> int:
    planted = ("search:file", "context:file", "compile:symbol")
    corpus = [planted + (f"noise{i}",) for i in range(4)]
    corpus += [("search:symbol", "context:symbol", f"other{i}") for i in range(3)]
    found = mine(corpus)
    exact = found == [{"steps": list(planted), "support": 4}]
    print(json.dumps({"self_test": "ok" if exact else "FAIL", "candidates": found}, indent=2))
    return 0 if exact else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", help="dir containing runs-* artifact dirs")
    ap.add_argument(
        "--receipts",
        help="dir of *-receipt.json files with a steps list (spec-B corpus)",
    )
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--out", help="write candidates JSON here")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.corpus and not args.receipts:
        ap.error("--corpus or --receipts required")
    seqs = []
    if args.corpus:
        for f in sorted(Path(args.corpus).glob("runs-*/*.md")):
            sig = signature(f.read_text(errors="replace"))
            if sig:
                seqs.append(sig)
    if args.receipts:
        for f in sorted(Path(args.receipts).glob("*-receipt.json")):
            try:
                steps = json.loads(f.read_text(errors="replace")).get("steps")
            except (ValueError, AttributeError):
                continue
            if isinstance(steps, list) and steps:
                seqs.append(tuple(str(s) for s in steps))
    cands = mine(seqs)
    payload = {"artifacts": len(seqs), "candidates": cands}
    print(json.dumps(payload, indent=2))
    if args.out:
        Path(args.out).write_text(json.dumps(payload, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
