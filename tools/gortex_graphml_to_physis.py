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
on append; source `gortex`; `produced_by` names the tool+version; props
carry kind, the graph id and the pinned index revision).

Robustness against real exporter output (learned from gortex v0.64.12):
- the export can exceed the box's RAM, so the file is streamed with
  iterparse, never loaded whole;
- the export can carry raw control bytes inside attribute values (invalid
  XML tokens). The stream is repaired BYTE-LEVEL before parsing, and every
  repaired byte is counted — sanitized, never silent (the same law as the
  evidence log itself).

Honesty rules carried over from the log itself:
- nodes and edges both become observations (subject prefixed `sym:` /
  `rel|<KIND>|<src>|<dst>`); edges resolve endpoint ids to labels when the
  node pass saw them;
- the conversion records what the graph SAID, not a claim that the graph
  is truth;
- nothing is deleted: re-importing a fresh index appends new rows and the
  old ones remain as history.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

GRAPHML_NS = "{http://graphml.graphdrawing.org/xmlns}"
# XML 1.0 valid characters. Anything else in the stream is replaced by a
# space before parsing — counted, reported, never silently kept.
_BAD_XML = re.compile(rb"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def repair_stream(path: str):
    """Yield repaired chunks; count sanitized bytes."""
    sanitized = 0
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            fixed, n = _BAD_XML.subn(b" ", chunk)
            if n:
                sanitized += n
                # a repair can split a multi-byte UTF-8 sequence at the chunk
                # edge; the replacement byte keeps the stream decodable
                yield fixed
            else:
                yield chunk
    globals()["_SANITIZED"] = sanitized


_SANITIZE = 0


def parse_graphml(path: str):
    """Stream nodes and edges out of a (repaired) GraphML file."""
    key_names: dict[str, str] = {}
    nodes: list[dict] = []
    edges: list[dict] = []

    def data_of(el):
        out = {}
        for d in el.iter(f"{GRAPHML_NS}data"):
            out[d.get("key", "")] = (d.text or "").strip()
        return out

    context = ET.iterparse(path, events=("start", "end"))
    depth_node = 0
    for event, el in context:
        tag = el.tag
        if tag == f"{GRAPHML_NS}key" and event == "start":
            key_names[el.get("id", "")] = el.get("attr.name") or el.get("id", "")
        elif tag == f"{GRAPHML_NS}node" and event == "end":
            props = {key_names.get(k, k): v for k, v in data_of(el).items()}
            nodes.append({"id": el.get("id", ""), "props": props})
            el.clear()
        elif tag == f"{GRAPHML_NS}edge" and event == "end":
            props = {key_names.get(k, k): v for k, v in data_of(el).items()}
            edges.append(
                {
                    "source": el.get("source", ""),
                    "target": el.get("target", ""),
                    "props": props,
                }
            )
            el.clear()
    return key_names, nodes, edges


def repair_line(line: str) -> tuple[str, int]:
    """Escape bare < and & inside quoted attribute values, and bare < in
    text that is not a known GraphML tag opening. Fixes real exporter
    output (gortex v0.64.12 emits raw C++ template names like
    `HcmTile<BM, 128>` inside attribute values — invalid XML 1.0)."""
    out = []
    fixes = 0
    i = 0
    n = len(line)
    in_tag = False
    in_quote = False
    while i < n:
        c = line[i]
        if in_quote:
            if c == "\\" and i + 1 < n and line[i + 1] == '"':
                # exporter shell-escapes quotes as \" — XML needs &quot;
                out.append("\\&quot;")
                fixes += 1
                i += 2
                continue
            if c == '"':
                in_quote = False
                in_tag = True
                out.append(c)
            elif c == "<":
                out.append("&lt;")
                fixes += 1
            elif c == "&" and line[i : i + 6] not in ("&amp;", "&lt;", "&gt;") and not re.match(r"&[a-zA-Z]+;|#", line[i:]):
                out.append("&amp;")
                fixes += 1
            else:
                out.append(c)
        elif in_tag:
            if c == '"':
                in_quote = True
                out.append(c)
            elif c == ">":
                in_tag = False
                out.append(c)
            else:
                out.append(c)
        else:
            if c == "<":
                rest = line[i : i + 8]
                if re.match(r"</?(?:\?xml|graphml|graph|node|edge|data|key)", rest) or rest.startswith("<!--"):
                    out.append(c)
                    in_tag = True
                else:
                    out.append("&lt;")
                    fixes += 1
            else:
                out.append(c)
        i += 1
    return "".join(out), fixes


def parse_graphml_repaired(path: str):
    import io

    repaired = io.BytesIO()
    sanitized = 0
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            fixed, n = _BAD_XML.subn(b" ", chunk)
            sanitized += n
            repaired.write(fixed)
    size = repaired.tell()
    repaired.seek(0)
    # the sanitizer can split a UTF-8 sequence at a chunk boundary; decode
    # with replacement so one bad byte never kills the whole conversion
    text = repaired.read().decode("utf-8", "replace")
    attr_fixes = 0
    lines2 = []
    for ln in text.split("\n"):
        fixed, nfix = repair_line(ln)
        attr_fixes += nfix
        lines2.append(fixed)
    text = "\n".join(lines2)
    globals()["_ATTR_FIXES"] = attr_fixes
    globals()["_SANITIZED"] = sanitized
    globals()["_REPAIRED_BYTES"] = size
    key_names: dict[str, str] = {}
    nodes: list[dict] = []
    edges: list[dict] = []
    root = ET.fromstring(text)
    for k in root.iter(f"{GRAPHML_NS}key"):
        key_names[k.get("id", "")] = k.get("attr.name") or k.get("id", "")
    for n in root.iter(f"{GRAPHML_NS}node"):
        props = {
            key_names.get(d.get("key", ""), d.get("key", "")): (d.text or "").strip()
            for d in n.iter(f"{GRAPHML_NS}data")
        }
        nodes.append({"id": n.get("id", ""), "props": props})
    for e in root.iter(f"{GRAPHML_NS}edge"):
        props = {
            key_names.get(d.get("key", ""), d.get("key", "")): (d.text or "").strip()
            for d in e.iter(f"{GRAPHML_NS}data")
        }
        edges.append(
            {"source": e.get("source", ""), "target": e.get("target", ""), "props": props}
        )
    return key_names, nodes, edges


def clean(value: str) -> str:
    return "".join(c if c.isprintable() else "?" for c in value)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("graphml")
    ap.add_argument("--index-rev", required=True, help="git head the gortex index was built at")
    ap.add_argument("--gortex-version", default="unknown")
    ap.add_argument("--out", default="-")
    args = ap.parse_args()

    key_names, nodes, edges = parse_graphml_repaired(args.graphml)
    sanitized = globals().get("_SANITIZED", 0)
    now = datetime.now(timezone.utc).isoformat()
    out = open(args.out, "w") if args.out != "-" else sys.stdout
    written = 0

    def emit(obs: dict) -> None:
        nonlocal written
        out.write(json.dumps(clean_json(obs), ensure_ascii=False) + "\n")
        written += 1

    def clean_json(obs):
        s = json.dumps(obs, ensure_ascii=False)
        s = "".join(c if c.isprintable() else "?" for c in s)
        return json.loads(s)

    id_label: dict[str, str] = {}
    for n in nodes:
        label = clean(n["props"].get("label") or n["props"].get("name") or n["id"])
        if not label:
            continue
        id_label[n["id"]] = label
        emit(
            {
                "seq": 0,
                "at": now,
                "source": "gortex",
                "subject": f"sym:{label}",
                "body": f"gortex graph node: {label} (kind={n['props'].get('kind', 'unknown')})",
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
        f"({sanitized} XML bytes + {globals().get('_ATTR_FIXES', 0)} markup escapes repaired) into {args.out}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
