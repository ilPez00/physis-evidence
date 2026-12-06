# Integrating Gortex with physis — the recipe

Status: design + partially verified. Gortex (v0.64.12) is a code-intelligence
engine: it parses a repo into a structural graph (symbols, files, relations,
communities) and serves targeted context to coding agents over MCP. Physis is
the evidence layer. They are complementary by construction — Gortex knows
*what the code is*, Physis knows *what anyone claimed, observed, or verified
about it*.

## Verified so far

| Claim | Status |
|---|---|
| Gortex indexes a physis repo cleanly | ✅ `gortex track` + daemon: physis-next (9,027 files) indexed **fresh** at the exact git head |
| Both speak Cypher | ✅ verified end-to-end: gortex export (needs `--kinds` — the unfiltered export exceeds the daemon's tool deadline on a degraded store) loaded beside the physis world export into ONE Relate store; cross-graph query joins the two views of the same file |
| Side-by-side Cypher query | ✅ `MATCH (g:GortexNode) WHERE g:File MATCH (p:FILE) WHERE g.file_path = ("physis-evidence-src/" + p.label)` → 54/54 files joined; one row = gortex's language/lines + physis's evidence_seqs/seq span |
| Fair-play arm B | ✅ tried: `--entry-point` on the correct file returned the **byte-identical wrong briefing** (0 mentions of the target file) — the entry point does not anchor task-mode ranking. Recorded in the arm-0 receipt, not over-read. |
| Side-by-side Cypher query | ⏳ pending the gortex export |

## The four integration seams

### 1. Gortex indexes; Physis records (the provenance seam)

Every Gortex-derived relation becomes an observation in the physis log:

```
subject: rel|CALLS|file:a.rs::f|file:b.rs::g
source:  gortex:0.64.12
body:    gortex index rev b42ae74c5
props:   kind=derived, tool=gortex.find_callers
```

The win: when the code changes (new revision), the derived claims don't
silently rot — they are tied to the index revision, and a re-index appends
*new* observations while the old ones stay readable as history. Staleness
becomes a queryable fact, not an ambient assumption.

### 2. Context with citations (the retrieval seam)

Pipeline: Gortex narrows *which code matters* (fast, structural, lexical) →
Physis compiles the context packet *with evidence spans* through its
admission boundary. The agent receives: "these are the relevant symbols
(Gortex, seq N) AND here is what has been claimed/verified about them
(Physis, seqs M1..Mk), and here is what remains UNVERIFIABLE."

### 3. One graph, two projections (the query seam)

Both engines export Cypher. In Relate (or Neo4j), load both:

- physis: `world.cypher` — entities, typed relations, evidence spans,
  per-label uniqueness constraints.
- gortex: `graph.cypher` — symbols, calls, containment.

Cross-graph edges connect them (`(:Symbol {name})-[:DESCRIBES]->(:Entity)`),
so one query traverses "the code as it is" and "the claims about the code"
with provenance from both sides.

### 4. Blast radius vs blast evidence (the workflow seam)

Gortex `prs` maps what a PR *touches* (structural impact). Physis records
what was *predicted, measured, and verified* about the change (receipts).
Together: the review surface shows structural reach AND the evidence
history — "the author changed three files; the structure says five callers;
the tests established one; the reviewer found the rest; every one of those
four statements cites its source."

## Security / isolation (from the benchmark protocol)

| Operation | Default permission |
|---|---|
| Gortex indexing | read |
| Physis observation | read |
| Context compilation | read |
| Evidence comparison | read |
| Speculative edits | isolated simulation |
| Actual edits | explicit approval |
| Test execution | controlled execution |

Neither engine grants the other write authority. The log is the only write
surface, and it is append-only.

## Export findings (recorded honestly, v0.64.12)

- **Cross-repo leakage**: `gortex export .` on repo X emitted nodes from
  every tracked repo (`repo_prefix: 'Agora'` rows in the physis-evidence
  export; 109k nodes for a ~15-file repo). Mitigation: filter by
  `workspace_id` at load time (359 nodes) — but the default is leaky.
- **Malformed XML**: the GraphML export carries raw control bytes AND
  unescaped `<` from C++ template names (`HcmTile<BM, 128>`) AND raw
  shell-escaped `\"` inside attribute values — invalid XML 1.0 in three
  distinct ways. The bridge repairs all three and counts every fix
  (1,756 escapes on the real export).
- **Deadline behavior**: the unfiltered export fails with a ~59s tool
  deadline; `--kinds function,file` completes. The filtered Cypher is
  still 355 MB.
- Bridge on the real export: 109,032 nodes + 839,152 edges → 948,184
  observations.

## The bridge — shipped

`tools/gortex_graphml_to_physis.py` implements seam 1 against the standard
GraphML export (`gortex export <repo> --format graphml`): every node and
edge becomes an observation with `source: gortex`, `produced_by:
gortex:<version>` and `index_rev` pinned, seq left for the store to assign.
Re-importing a fresh index appends; the old rows remain as history. The
four-arm benchmark harness (`benchmark/`) is open-sourced alongside it:
protocol, pre-registered task sheets, scorer, run discipline.

## Next

1. Re-run the gortex Cypher export when omo recovers; load beside
   `world.cypher` in Relate; one cross-graph query as the arm-D existence
   proof.
2. Run the bridge on a real gortex GraphML export (format-identical test
   passed on a standard sample; the real file is the remaining check).
3. Arm D scoring in the benchmark.

## Benchmark-correction note (2026-12-06)

The arm-C run exposed the question→object step as the pipeline's weak
link: BM25 search abstained on all six architecture-discovery questions.
The context step (handed the object) is fast and honest. The integration
seam with Gortex is therefore also the fix: Gortex's structural index is
exactly the question→object mapper the pipeline needs — which is arm D's
real hypothesis, now with a measured reason to exist.
