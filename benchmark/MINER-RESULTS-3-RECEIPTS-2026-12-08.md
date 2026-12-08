# Trajectory miner — 3-receipt corpus (2026-12-08)

Spec-B miner over loop receipts with a `steps` list.

- Corpus: 3 step-carrying receipts (editor-opaque-path-v36,
  strip-sites-v35, gui-tab-smoke-v37).
- Result: **0 candidates**.
- Reason (measured, not a miner bug): the three sequences share
  no closed subsequence of length ≥3 with support ≥3. They share
  the 2-step tail [`gate-omo`, `ship-pr`]; their heads are
  heterogeneous (`probe-sites/design-target-path/patch-physis-task`,
  `census-strip-sites/patch-original-id-sites`,
  `probe-all-tabs/write-render-smoke`). MIN_LEN=3 + support=3
  is correctly unmet.
- Per-spec non-goals hold: candidates are proposals only, never
  auto-applied; replay evaluation runs only once a candidate exists.

## Recording convention (prospective)

Step vocabulary, canonical per slice: `probe`, `design`,
`patch`, `gate`, `ship` (+ slice-specific suffixes after a `/`),
so cross-slice mining works. Receipts record steps at ship time,
finely labelled within a slice. Backfilled receipts keep their
original labels (no rewriting). Future runs: receipts recorded
under the convention will share ≥3-step prefixes and mine.

## Next evaluation (pre-registered in gap design notes)

With ≥3 convention-labelled receipts: candidates replayed on
sibling tasks; success = replay green ≥ candidate's own observed
rate − 1 run. No claim without the run.
