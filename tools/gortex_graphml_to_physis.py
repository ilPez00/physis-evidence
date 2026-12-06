#!/usr/bin/env python3
"""gortex GraphML export → physis observation JSONL.

The provenance seam of the Gortex integration (see INTEGRATION.md): the
structural graph a code-intelligence engine derives becomes observations
in an append-only evidence log, so derived claims carry the index revision
that produced them and staleness becomes a queryable fact instead of an
ambient assumption.

Input: a GraphML file as emitted by `gortex export <repo> --format graphml`
(standard GraphML: <key> declarations, <node id data.../>, <edge source
target data.../>). Output: one JSON object per line, shaped exactly like
`physis_kernel::Observation` (seq left at 0 — the store assigns real seqs
on append; `at` left as the conversion time; source `gortex`; `produced_by`
names the tool+version; props carry kind, the graph id and the pinned
index revision).

Usage:
  python3 gortex_graphml_to_physis.py graph.graphml \\
      --index-rev b42ae74c5 --out gortex-graph.jsonl

Honesty rules carried over from the log itself:
- nodes and edges both become observations (subject prefixed `sym:` /
  `rel|<KIND>|<src>|<dst>`), never merged silently;
- the conversion is one-directional and lossy on purpose: it records what
  the graph SAID, not a claim that the graph is truth — `certified`-style
  status is the consumer's job;
- nothing is deleted: re-importing a fresh index appends new rows and the
  old ones remain as history.
"""
from __future__ import annotations

import argparse
import json
import sys
import uuid
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

GRAPHML_NS = "{http://graphml.graphdrawing.org/xmlns}"


def parse_graphml(path: str) -> tuple[dict, list[dict], list[dict]]:
    tree = ET.parse(path)
    root = tree.getroot()
    key_names: dict[str, str] = {}
    for k in root.iter(f"{GRAPHML_NS}key"):
        key_id = k.get("id", "")
        key_names[key_id] = k.get("attr.name") or k.get("id", "")
    nodes, edges = [], []
    graph = root.find(f"{GRAPHML_NS}graph")
    if graph is None:
        raise SystemExit("no <graph> element — is this a GraphML file?")
    for n in graph.iter(f"{GRAPHML_NS}node"):
        props = {
            key_names[d.get("key", "")]: (d.text or "").strip()
            for d in n.iter(f"{GRAPHML_NS}data")
        }
        nodes.append({"id": n.get("id", ""), "props": props})
    for e in graph.iter(f"{GRAPHML_NS}edge"):
        props = {
            key_names[d.get("key", "")]: (d.text or "").strip()
            for d in e.iter(f"{GRAPHML_NS}data")
        }
        edges.append(
            {
                "source": e.get("source", ""),
                "target": e.get("target", ""),
                "props": props,
            }
        )
    return key_names, nodes, edges


def clean(value: str) -> str:
    """Observation subjects and bodies are text: strip control characters,
    keep everything else. Unprintable leftovers stay as `?` and the count
    is reported — the log never silently drops a fact."""
    return "".join(c if c.isprintable() else "?" for c in value)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("graphml")
    ap.add_argument("--index-rev", required=True, help="git head the gortex index was built at")
    ap.add_argument("--gortex-version", default="unknown")
    ap.add_argument("--out", default="-")
    args = ap.parse_args()

    key_names, nodes, edges = parse_graphml(args.graphml)
    now = datetime.now(timezone.utc).isoformat()
    out = open(args.out, "w") if args.out != "-" else sys.stdout
    sanitized = 0
    written = 0

    def emit(obs: dict) -> None:
        nonlocal written, sanitized
        before = json.dumps(obs, ensure_ascii=False)
        after = clean(before)
        if after != before:
            sanitized += 1
        out.write(json.dumps(json.loads(after), ensure_ascii=False) + "\n")
        written += 1

    id_label: dict[str, str] = {}
    for n in nodes:
        label = clean(n["props"].get("label") or n["props"].get("name") or n["id"])
        if not label:
            continue
        id_label[n["id"]] = label
        body = f"gortex graph node: {label} (kind={n['props'].get('kind', 'unknown')})"
        emit(
            {
                "seq": 0,
                "at": now,
                "source": "gortex",
                "subject": f"sym:{label}",
                "body": body,
                "produced_by": f"gortex:{args.gortex_version}",
                "props": {
                    "kind": "gortex-node",
                    "node_kind": n["props"].get("kind", "unknown"),
                    "graph_id": n["id"],
                    "index_rev": args.index_rev,
                },
            }
        )

    for e in edges:
        kind = clean((e["props"].get("label") or e["props"].get("kind") or "RELATED").upper())
        # resolve graph ids to the labels the node pass recorded, so edge
        # subjects are readable (`rel|TESTED_BY|sym:f|sym:t`), falling back
        # to the raw id when the endpoint node was skipped
        src = id_label.get(e["source"], clean(e["source"]))
        dst = id_label.get(e["target"], clean(e["target"]))
        if not src or not dst:
            continue
        emit(
            {
                "seq": 0,
                "at": now,
                "source": "gortex",
                "subject": f"rel|{kind}|{src}|{dst}",
                "body": f"gortex graph edge: {src} -{kind}-> {dst}",
                "produced_by": f"gortex:{args.gortex_version}",
                "props": {
                    "kind": "gortex-edge",
                    "edge_kind": kind,
                    "index_rev": args.index_rev,
                },
            }
        )

    if out is not sys.stdout:
        out.close()
    print(
        f"converted {len(nodes)} nodes + {len(edges)} edges -> {written} observations "
        f"({sanitized} sanitized) into {args.out}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
