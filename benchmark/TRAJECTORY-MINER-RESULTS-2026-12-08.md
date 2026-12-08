# Trajectory miner — first corpus run (2026-12-08)

Spec-B miner (`runners/mine-trajectories.py`): frequent closed
step-subsequences (len ≥3, support ≥3 distinct runs), candidates
only, never auto-applied.

- Self-test (planted pattern): **ok** — finds exactly
  `search:file → context:file → compile:symbol`, support 4.
- Benchmark corpus (`runs-*/*.md`): 83 artifacts parse to
  2-section signatures (search/context), below MIN_LEN=3 →
  **0 candidates by construction** (measured, not a miner bug:
  artifacts record harness steps, not agent trajectories).
- Receipts corpus (`--receipts`, new mode): 2 step-carrying
  receipts (editor-opaque-path-v36, strip-sites-v35; steps
  backfilled from session record with in-file provenance,
  physis-next PR #605). Combined run: 85 artifacts,
  **0 candidates** — support <3 until ≥3 governed slices ship
  with steps recorded at ship time (convention from 2026-12-08).

Next evaluation per spec (pre-registered in gap notes): replay
candidates on sibling tasks once ≥1 candidate exists; no claim
without the run.
