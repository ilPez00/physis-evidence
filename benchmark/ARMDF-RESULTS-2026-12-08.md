# Arm F results — structure-first mapper + gortex-fed compile (2026-12-08)

PRE-REGISTERED before execution (2026-12-08, this file written
first): variant of arm D (`ARMD-RESULTS-2026-12-07.md`) where
the mapper re-ranks the joint search hit list structure-first
(kind rank file < package < module < symbol < test < other,
stable within kind) instead of taking semantic top-1.
Context step identical: `physis compile --focus <variant top>`
on armc-world5 with the F0 question. Mapper input: arm D
artifacts' search sections (joint search verbatim). Binary:
container `physis-1.10.0` (arm D ran a 1.10.0-era binary;
version-line parity noted as a limit).

Bar: F is "at least as good as D" iff acted-on agreement with
D (same focus id) ≥ 7/9 AND body fulls ≥ 7/9 under
`score.py --arm F`. Any other outcome is recorded as-was.

## Results

| Credit | Full | Partial | Miss |
|---|---|---|---|
| body | 7 | 0 | 2 |

Acted-on agreement with D: **5/9** (same: tasks 2, 4, 6-abstain,
7, 10; diff: 3, 5, 8, 9). Task 5 differs only in granularity
(`file:` vs `document:…::75` of the same path); tasks 3, 8, 9
pick genuinely different files — yet body credit is unchanged
(3, 8 full under both; 9 miss under both; 5 full under both).

**Verdict against the pre-registered bar: NOT MET** (agreement
5/9 < 7 required), with body credit identical to D (7/9).
Reading: structure-first re-ranking swaps the acted-on object
on 4/9 tasks without moving outcome credit — the mapper's
choice is not credit-load-bearing on this task set, and
semantic top-1 remains the simpler default. No engine change
warranted. Artifacts: `runs-armf-2026-12-08/`; runner
`runners/run-armf.py`; scored CSV in session record.
