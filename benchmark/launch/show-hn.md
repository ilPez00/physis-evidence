# Show HN draft (2026-12-07)

Title: Show HN: Physis – an evidence engine that abstains when it can't know

Text:

Physis observes a world (files, machines, feeds — anything with an
observer), records every fact as an append-only observation with
provenance, and folds the log into a typed world model through an
admission boundary that refuses what it cannot measure. Agents query it
over MCP; answers carry the receipts.

Three things I'd loveHN's take on:

- Abstention: five questions about nonexistent subsystems all get
  "nothing in this world's evidence names these terms." The first
  version failed this test (answered 4/5 confidently) — the failure and
  the fix are published in the benchmark record.
- A pre-registered benchmark: ground truth committed before any run,
  mechanical scorer, negative controls, second-operator replication.
- Export to Relate: 272k observations become a 71,673-node graph with
  per-fact provenance in 78 s.

Known limits, stated: behavioural questions whose facts live in code
bodies still miss; a question phrased with synonyms the code never uses
abstains; the whole thing is one operator + AI agents.

Repo (Apache-2.0): https://github.com/ilPez00/physis-evidence
Engine tree: physis-next (same org). Benchmark: /benchmark.
