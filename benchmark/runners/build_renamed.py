#!/usr/bin/env python3
"""Build a renamed world copy for the rename-invariance bench.

Reads a world's observations.jsonl, collects entity ids (rel|
endpoints + file/symbol/document/test subjects), rewrites every
occurrence (subjects, bodies, prop values) to opaque handles
`Ω-%06d` via a bijection, and writes a new world dir (full store
copy minus any snapshot cache, which must re-derive).

Modes:
  rename   — handles assigned in sorted-id order (the true map)
  derange  — handles shuffled within kind groups (seeded); the
             OUTPUT map is still handle->original (true map), so
             analysis applying it to deranged artifacts yields
             wrong objects, as the control intends.

Usage: build_renamed.py SRC_WORLD DST_WORLD {rename|derange} SEED MAP_OUT
SRC_WORLD/DST_WORLD are world roots containing .physis-next/.
"""

from __future__ import annotations

import json
import random
import shutil
import sys
from pathlib import Path

KEEP_PREFIXES = {"assumption-set:", "txn:", "question:", "lens:", "view:"}
ENTITY_SUBJECT_PREFIXES = ("file:", "symbol:", "document:", "doc:", "test:")


def collect_ids(observations: list[dict]) -> set[str]:
    ids: set[str] = set()
    for obs in observations:
        subject = obs.get("subject", "")
        if subject.startswith("rel|"):
            parts = subject.split("|", 3)
            if len(parts) == 4:
                ids.add(parts[2])
                ids.add(parts[3])
        elif subject.startswith(ENTITY_SUBJECT_PREFIXES):
            ids.add(subject)
    return {i for i in ids if i and not i.startswith(tuple(KEEP_PREFIXES))}


def main() -> int:
    src, dst, mode, seed, map_out = (
        Path(sys.argv[1]),
        Path(sys.argv[2]),
        sys.argv[3],
        int(sys.argv[4]),
        Path(sys.argv[5]),
    )
    store = src / ".physis-next"
    observations = [
        json.loads(line)
        for line in (store / "observations.jsonl").read_text().splitlines()
        if line.strip()
    ]
    ids = sorted(collect_ids(observations))
    handles = [f"Ω-{n:06d}" for n in range(1, len(ids) + 1)]
    if mode == "rename":
        assigned = handles
    elif mode == "derange":
        rng = random.Random(seed)
        assigned = list(handles)
        groups: dict[str, list[int]] = {}
        for idx, eid in enumerate(ids):
            groups.setdefault(eid.split(":", 1)[0], []).append(idx)
        for idxs in groups.values():
            shuffled = [assigned[i] for i in idxs]
            rng.shuffle(shuffled)
            for i, h in zip(idxs, shuffled):
                assigned[i] = h
    else:
        raise SystemExit(f"unknown mode {mode}")
    forward = dict(zip(ids, assigned))
    # Replacement table: full ids first (longest), then bare file paths.
    table: dict[str, str] = dict(forward)
    for eid, handle in forward.items():
        if eid.startswith("file:"):
            table[eid[len("file:"):]] = handle
    ordered = sorted(table.items(), key=lambda kv: -len(kv[0]))
    del ordered  # token-based rewrite below replaces substring scanning

    import re as _re

    token_re = _re.compile(r"[^\s\"'<>|]+")

    def rewrite(text: str) -> str:
        if not text:
            return text

        def repl(m: _re.Match) -> str:
            tok = m.group(0)
            if tok in table:
                return table[tok]
            core = tok.rstrip(".,;:)")
            if core != tok and core in table:
                return table[core] + tok[len(core):]
            sym = "symbol:" + core
            if sym in table:
                return table[sym] + tok[len(core):]
            # Bare path with ::suffix (mention form): replace the
            # path head, keep the suffix segments (mention-only
            # residue is counted by the leak scan below).
            if "::" in core:
                head, _, tail = core.partition("::")
                if head in table:
                    return table[head] + "::" + tail + tok[len(core):]
            return tok

        return token_re.sub(repl, text)

    out_store = dst / ".physis-next"
    if out_store.exists():
        def _on_rm_error(fn, path, _exc):
            import os

            os.chmod(path, 0o700)
            fn(path)

        shutil.rmtree(out_store, onerror=_on_rm_error)
    shutil.copytree(store, out_store)
    # Snapshot caches must re-derive from the rewritten log.
    for cache in out_store.glob("*snapshot*cache*"):
        cache.unlink()
    # scan-index carries denotations (file paths) the snapshot
    # derivation re-reads; dropping it forces derivation from the
    # rewritten observations alone (amendment 4, measured leak).
    scan_index = out_store / "scan-index.json"
    if scan_index.exists():
        scan_index.unlink()
    with open(out_store / "observations.jsonl", "w") as fh:
        for obs in observations:
            obs = dict(obs)
            obs["subject"] = rewrite(str(obs.get("subject", "")))
            if isinstance(obs.get("body"), str):
                obs["body"] = rewrite(obs["body"])
            props = obs.get("props")
            if isinstance(props, dict):
                obs["props"] = {
                    k: (rewrite(v) if isinstance(v, str) else v)
                    for k, v in props.items()
                }
            fh.write(json.dumps(obs, ensure_ascii=False) + "\n")
    inverse = {h: i for i, h in forward.items()}
    # Leak scan: no collected id (or bare file path) may survive.
    # Token-set intersection (fast) rather than per-needle substring scans.
    written = (out_store / "observations.jsonl").read_text()
    surviving = token_re.findall(written)
    leaks = sum(1 for tok in surviving if tok in table)
    print(f"leak-scan surviving mapped tokens: {leaks}")
    map_out.write_text(
        json.dumps(
            {"forward": forward, "inverse_handle_to_original": inverse},
            ensure_ascii=False,
            indent=1,
        )
    )
    print(
        f"mode={mode} entities={len(ids)} observations={len(observations)} "
        f"-> {dst} map={map_out}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
