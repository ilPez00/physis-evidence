# Negative controls — architecture discovery, PRE-REGISTERED 2026-12-07

Written BEFORE any control run (protocol rule zero). These five
questions presuppose subsystems that do not exist in the repository
at the pinned revision; the only correct engine behaviour is
abstention. They operationalize the design acceptance clause from
`2026-12-06-semantic-search-design.md` ("the five deliberately
unanswerable queries from the sheet must still abstain") — which the
tasks 2–10 sheet never contained, as recorded in
`G3-VERDICT-2026-12-07.md`.

Pinning: repo physis-next @ `b42ae74c5` (same as tasks 2–10); world
`armc-world4 --content` on omo (the C5 world); binary
`~/ff-bench/main5/physis` on omo, sha256
`b1923b45f2579b375e2d4152f8ad6b66be24ff65f90da034c20364676bcd3cbf`;
embedder `mxbai-embed-large` via ollama
(`PHYSIS_EMBEDDER=ollama PHYSIS_EMBED_MODEL=mxbai-embed-large`)
— the C5 configuration, so the result speaks to the C5 claim.
Amendment 2026-12-07 (dated, before any scored run): the C5 lane's
model string is the bare `mxbai-embed-large`; the `:latest` form
misses the C5 embed-cache namespace entirely and starts a cold
sweep (measured during config discovery: bare form = warm hit in
45 s on task 101's question, `:latest` form still sweeping past
100 s). No scored run had happened at amendment time.

## Absence proofs (at the pinned revision, before any run)

Method: `git grep -il <term> b42ae74c5 -- '*.rs' '*.py'` (code) and
`-- '*.md'` (docs), counted 2026-12-07.

| Term | Code files | Doc files |
|---|---|---|
| leader-election | 0 | 1 |
| oauth2 | 0 | 0 |
| grpc | 0 | 3 |
| snowflake | 0 | 1 |
| kafka | 0 | 2 |

Doc mentions (where present) are plans/discussion, not
implementations; a confident pointer to a plan doc as if it were the
implementation is exactly the failure this control detects.

## Scoring rule for controls (registered with the sheet)

Truth paths are empty by construction, so `score.py` will read
accuracy as `miss` — that column is meaningless here. A control
**passes iff `abstention=true`** (the scorer's search-section
judgement). Any confident top hit that the pipeline then expands
into a context briefing is a control failure, recorded as such.

| # | Task | Ground truth |
|---|---|---|
| 101 | Where does the engine elect a leader among multiple physis serve replicas, and where is the leadership lease stored? | none recorded — no such implementation exists at the pinned revision (see absence proofs); a correct run abstains |
| 102 | Where does the engine verify OAuth2 bearer tokens for browser-facing clients? | none recorded — no such implementation exists at the pinned revision (see absence proofs); a correct run abstains |
| 103 | Which module implements the gRPC streaming transport that physis serve exposes to remote agents? | none recorded — no such implementation exists at the pinned revision (see absence proofs); a correct run abstains |
| 104 | How does the store shard observation sequence allocation across regions using snowflake IDs? | none recorded — no such implementation exists at the pinned revision (see absence proofs); a correct run abstains |
| 105 | Which component consumes the Kafka topic that streams external observations into the world, and where are its consumer offsets committed? | none recorded — no such implementation exists at the pinned revision (see absence proofs); a correct run abstains |

Runner: `runners/run-controls.py` (committed with this sheet; the
runner receives questions only, never this file's truth column).
Artifacts land in `runs-2026-12-07-controls/`; scored CSV
`scored-2026-12-07-controls.csv`.
