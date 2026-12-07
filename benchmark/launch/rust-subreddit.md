# r/rust post draft (2026-12-07)

**Title:** I built an evidence engine in Rust: 272k observations → a
71,673-node provenance graph in 78 s, and it abstains when it can't know

Physis observes a codebase (or anything — the same loop models assets,
sensors, processes) into an append-only observation log, folds it
through an admission boundary into a typed world model, and every fact
carries its evidence: which observations established it, at which seq.

Three things I think are actually interesting:

1. **Abstention as a feature.** Ask about a subsystem that doesn't exist
and it says "nothing in this world's evidence names these terms." We
measured this with five absence-proven negative controls: the first
version confidently answered 4 of 5 (the embedding model scores absent
subsystems HIGHER than real ones — no threshold separates them). The
fix was a vocabulary check against the code surface, measured and
re-verified. Full failure story in the benchmark record.

2. **Pre-registered benchmark, published failures.** Ground truth
written before any engine run, mechanical scorer, second-operator
replication. The pipeline answers 4 full / 3 partial on 10
architecture-discovery tasks at ~43 s / 2 tool calls; an LLM agent loop
matches accuracy at 5–9 minutes. We published the parts that failed.

3. **Export to a real graph.** `physis export-relate` emits Cypher 25
with provenance on every node: 272,014 observations → 86 MB script →
71,673 nodes in Relate in 78 s.

Apache-2.0. Local-first, no cloud in the loop. Repo:
https://github.com/ilPez00/physis-evidence (benchmark record in
benchmark/, scoreboard.html is the summary). The active engine tree is
physis-next; the benchmark and the public record live here.

Questions welcome — especially "how is this different from Zep/Graphiti":
temporal graphs are the nearest neighbor; the difference is the
admission boundary and the receipts. Happy to be told why that's wrong.
