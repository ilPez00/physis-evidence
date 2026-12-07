#!/usr/bin/env python3
"""Map-back + invariance analysis for the rename bench.

Usage: analyze_renamed.py NAMED_DIR RENAMED_DIR DERANGED_DIR MAP_JSON OUT_PREFIX

- B (renamed) artifacts: handles replaced by originals via the true map.
- C (deranged) artifacts: same true map applied (handles were
  shuffled within kinds, so mapped objects are wrong by design).
Writes mapped artifact dirs under OUT_PREFIX/{renamed,deranged}/
(mirror layout tasks/) and prints the per-task acted-on-object
comparison (search top hit) for A vs B vs C. Scoring proper is
done afterwards with score.py on the mapped dirs.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


def top_hit(text: str) -> str | None:
    m = re.search(r"--- search:\n(\S+)\s+(\S+)", text)
    if m and not m.group(1).startswith("no"):
        hit = m.group(2)
        # Snapshot renders doc: subjects as document: hits; normalize
        # so map-back comparisons are prefix-insensitive.
        if hit.startswith("doc:"):
            hit = "document:" + hit[len("doc:"):]
        return hit
    return None


def main() -> int:
    named_dir, renamed_dir, deranged_dir = (
        Path(sys.argv[1]),
        Path(sys.argv[2]),
        Path(sys.argv[3]),
    )
    table = json.loads(Path(sys.argv[4]).read_text())
    inverse: dict[str, str] = table["inverse_handle_to_original"]
    out_prefix = Path(sys.argv[5])

    def map_back(src: Path, dst: Path) -> dict[int, str | None]:
        dst.mkdir(parents=True, exist_ok=True)
        tops: dict[int, str | None] = {}
        for artifact in sorted(src.glob("*.md")):
            text = artifact.read_text()
            for handle in sorted(inverse, key=len, reverse=True):
                text = text.replace(handle, inverse[handle])
            (dst / artifact.name).write_text(text)
            m = re.search(r"task(\d+)", artifact.name)
            assert m is not None
            tid = int(m.group(1))
            tops[tid] = top_hit(text)
        return tops

    b_tops = map_back(renamed_dir, out_prefix / "renamed" / "tasks")
    c_tops = map_back(deranged_dir, out_prefix / "deranged" / "tasks")
    agree_b = agree_c = 0
    for tid in range(2, 11):
        a_text = (named_dir / f"2026-12-07-armC5CJ-task{tid}.md").read_text()
        a_top = top_hit(a_text)
        b_top, c_top = b_tops.get(tid), c_tops.get(tid)
        ok_b = a_top == b_top
        ok_c = a_top == c_top
        agree_b += ok_b
        agree_c += ok_c
        print(
            f"task {tid}: A={a_top} | B={'SAME' if ok_b else 'DIFF'} "
            f"({b_top}) | C={'SAME' if ok_c else 'DIFF'} ({c_top})"
        )
    print(f"H1 agreement B: {agree_b}/9   control C: {agree_c}/9")
    return 0


if __name__ == "__main__":
    sys.exit(main())
