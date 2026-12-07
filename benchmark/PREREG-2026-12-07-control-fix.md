# Pre-registration — negative-control fix, joint rerun (2026-12-07)

Written and committed BEFORE any fix implementation or joint run.
This is the follow-up registered in the G3 verdict addendum (§23):
the control clause failed under the C5 configuration (0/5 engine
abstentions), and any remedy must be evaluated jointly on controls
*and* answerable tasks, never tuned to the controls alone.

## Background measurements (already on record, not reused for tuning)

Controls under C5 (`scored-2026-12-07-controls.csv`): engine
returned 20 hits on all five unanswerable questions; top hits:
101 leader-election → doc (0.05), 102 oauth2 → doc (0.04),
103 grpc → `file:docs/MCP_SURFACE.md` (0.76),
104 snowflake → `file:crates/physis-exec/src/world.rs` (0.68),
105 kafka → doc (0.04). Answerable tasks 2–10 under C5: 4 full /
3 partial / 2 miss (`scored-2026-12-07-armC5.csv`, independently
re-scored identical in the G3 verdict).

## Arms (configuration changes only; world/binary/config as C5)

- **A0** = C5 unchanged (baseline numbers above; rerun only as
  drift check if the binary changes for A1/A2 implementation).
- **A1** = kind-aware semantic floor: `document`-kind hits require
  raw lane cosine ≥ 0.85 to be returned; below the floor they are
  treated as absent (abstention path). Symbol/file hits unchanged.
- **A2** = A1 plus the same 0.85 gate for `file:` hits whose path
  is under `docs/`.

Thresholds are registered here from the *prior* distributions
above (control doc hits at 0.04–0.05, docs-file hit at 0.76), not
from any joint-rerun result. If A1/A2 implementation cannot express
exactly this gate in the lane-score floor mechanism (the C2 fix
made the floor read the raw lane score carried on the row), the
deviation is recorded as an amendment before runs, never silently.

## Claims

- **H1 (controls):** A2 converts at least 3/5 controls to
  abstention (scorer `abstention=true` *and* inspection confirms
  the marker is the engine's, not a retrieved snippet's — the
  §23 false-positive lesson: marker-in-snippet does not count).
- **H2 (no answerable regression):** A2 keeps tasks 2–10 at ≥3/9
  full (C5 baseline 4/9).
- **Control arm:** deranged-truth scoring of A2 artifacts must
  yield 0 full (scorer sanity), as in the framing preregistration.

## Protocol

Joint rerun per arm: tasks 2–10 + controls 101–105, same world
(`armc-world4 --content`), same binary except the floor change,
bare `mxbai-embed-large`. ~14 runs × ~45 s per arm. Artifacts to
`runs-controlfix-2026-12-07/A<k>/`; scored with committed
`score.py`; verdicts recorded in an addendum to
`G3-VERDICT-2026-12-07.md` with per-task tables. n=5 controls /
n=9 tasks: all rates quoted with denominators; one-task flips are
reported as flips, not trends. Exclusions: timeouts → INVALID
artifacts, counted.

## Explicit non-goals

No threshold search over the joint results (a second threshold
round needs a new pre-registration). No changes to the control
sheet or tasks sheet. Claim scope if H1/H2 pass: "kind-aware
floors fix the measured control failures under the C5
configuration" — not a general abstention guarantee.
