#!/usr/bin/env python3
"""Derivation-mode rename analysis (amendment 5).

Conditions: A = named baseline artifacts (laneoff2-named);
B = world + PHYSIS_OPAQUE=1 (canonical salt "");
C = world + PHYSIS_OPAQUE=derange42 (salted derangement space).

Maps are computed from the named world's entity universe
(object list --json ids) with the same sha256 handle function
the engine uses: handle = Ω-<first 6 bytes hex of
sha256(salt + ":" + id)> (salt "" → sha256(id)).

Outputs mapped dirs (B via canonical inverse, C via salted
inverse AND via kind-shuffled salted inverse for the control)
and prints A/B/C agreement per task.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import subprocess
import sys
from pathlib import Path


def handle_of(entity: str, salt: str) -> str:
    payload = entity if not salt else f"{salt}:{entity}"
    return "Ω-" + hashlib.sha256(payload.encode()).hexdigest()[:12]


def top_hit(text: str) -> str | None:
    m = re.search(r"--- search:\n(\S+)\s+(\S+)", text)
    if m and not m.group(1).startswith("no"):
        hit = m.group(2)
        if hit.startswith("doc:"):
            hit = "document:" + hit[len("doc:"):]
        return hit
    return None


def universe(binary: str, world: str) -> list[str]:
    ids: set[str] = set()
    # Per-kind object lists (the unfiltered list truncates/paginates).
    for kind in ("file", "symbol", "document", "test"):
        out = subprocess.run(
            [binary, "object", "list", "--kind", kind, "--json"],
            capture_output=True,
            text=True,
            timeout=600,
            cwd=world,
        ).stdout
        ids.update(re.findall(r'"[^"]*id"\s*:\s*"([^"]+)"', out))
    # Snapshot-cache entity ids: the complete derived universe.
    # (Per-kind object lists truncate at 50 rows — amendment-7
    # task 3's top handle was missing from the universe for exactly
    # this reason; measured 2026-12-07, correction recorded.)
    cache_path = Path(world) / ".physis-next" / "snapshot-cache.json"
    if cache_path.exists():
        try:
            cached = json.loads(cache_path.read_text())
            ids.update(cached.get("entities", {}).keys())
        except Exception:
            pass
    # Observation subjects + rel endpoints (covers derived chunks
    # named at ingest: doc:/document:/file:/symbol:/test: subjects).
    obs_path = Path(world) / ".physis-next" / "observations.jsonl"
    for line in obs_path.read_text().splitlines():
        if not line.strip():
            continue
        subject = json.loads(line).get("subject", "")
        if subject.startswith("rel|"):
            parts = subject.split("|", 3)
            if len(parts) == 4:
                ids.add(parts[2])
                ids.add(parts[3])
        elif subject.startswith(("file:", "symbol:", "document:", "doc:", "test:")):
            ids.add(subject)
    # Display prefix: hits render doc: subjects as document: ids.
    normalized = set()
    for i in ids:
        normalized.add("document:" + i[4:] if i.startswith("doc:") else i)
    return sorted(normalized)


def apply_map(src: Path, dst: Path, inverse: dict[str, str]) -> dict[int, str | None]:
    dst.mkdir(parents=True, exist_ok=True)
    tops: dict[int, str | None] = {}
    handles = sorted(inverse, key=len, reverse=True)
    for artifact in sorted(src.glob("*.md")):
        text = artifact.read_text()
        for handle in handles:
            text = text.replace(handle, inverse[handle])
        (dst / artifact.name).write_text(text)
        m = re.search(r"task(\d+)", artifact.name)
        assert m is not None
        tops[int(m.group(1))] = top_hit(text)
    return tops


def main() -> int:
    binary, world = sys.argv[1], sys.argv[2]
    named_dir, b_dir, c_dir = Path(sys.argv[3]), Path(sys.argv[4]), Path(sys.argv[5])
    out_prefix = Path(sys.argv[6])
    ids = universe(binary, world)
    print(f"universe: {len(ids)} entities")
    inv_a = {handle_of(i, ""): i for i in ids}
    inv_c = {handle_of(i, "derange42"): i for i in ids}
    # Control: shuffle salted-inverse values within kind groups.
    rng = random.Random(42)
    groups: dict[str, list[str]] = {}
    for handle, original in inv_c.items():
        groups.setdefault(original.split(":", 1)[0], []).append(handle)
    inv_c_wrong = dict(inv_c)
    for handles in groups.values():
        values = [inv_c[h] for h in handles]
        rng.shuffle(values)
        for h, v in zip(handles, values):
            inv_c_wrong[h] = v

    b_tops = apply_map(b_dir, out_prefix / "renamed" / "tasks", inv_a)
    c_tops = apply_map(c_dir, out_prefix / "deranged-true" / "tasks", inv_c)
    cw_tops = apply_map(c_dir, out_prefix / "deranged" / "tasks", inv_c_wrong)

    agree = {"B": 0, "Ctrue": 0, "control": 0}
    for tid in range(2, 11):
        a_top = top_hit((named_dir / f"2026-12-07-armC5CJ-task{tid}.md").read_text())
        row = []
        for label, tops in (("B", b_tops), ("Ctrue", c_tops), ("control", cw_tops)):
            ok = a_top == tops.get(tid)
            agree[label] += ok
            row.append(f"{label}={'SAME' if ok else 'DIFF'}")
        print(f"task {tid}: A={a_top} | {' '.join(row)}")
    print(
        f"agreement B: {agree['B']}/9  C-true: {agree['Ctrue']}/9  "
        f"control(shuffled): {agree['control']}/9"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
