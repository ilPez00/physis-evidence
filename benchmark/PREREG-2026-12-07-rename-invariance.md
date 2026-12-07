# Pre-registration — rename invariance of retrieval (2026-12-07)

Written and committed BEFORE any renamed-world run. Origin: share
6b16f5d1 turn 21 ("Physis owns denotation. The model operates on
structure"; rename-every-ID test), adopted in plan §28.

## Question

Does the current engine's retrieval depend on entity
*denotations* (names/paths) or only on structure? If renaming
every entity identifier (structure preserved) changes which
object the pipeline acts on, the system has a naming dependency —
measured here at the engine retrieval layer. Model-side
invariance (an LLM consuming packets) is a separate claim and
out of scope for this registration.

## Conditions (same world content, same binary/config as joint)

- **A (named):** existing joint-run artifacts
  (`runs-controlfix-2026-12-07/tasks`) — reused, not rerun.
- **B (renamed):** copy of `armc-world4` with every entity id
  replaced by an opaque handle `Ω-%06d` (bijection over the
  sorted entity set; ids rewritten in subjects, `rel|` parts,
  bodies and props; kind prefixes dropped). Tasks 2–10 (F0)
  rerun with the joint runner protocol.
- **C (deranged control):** as B, but the bijection is shuffled
  within kind groups (seeded). Analysis maps C's acted-on
  objects back through the *true* B map, so C's apparent
  agreement must collapse if the metric is sensitive.

## Claims

- **H1 (invariance):** ≥7/9 tasks have the same acted-on object
  (search top hit, mapped back through the bijection) in B as
  in A.
- **H2 (no silent degradation):** body-credit fulls on
  map-back artifacts ≥ named body fulls − 1.
- **Control:** C agreement (same computation) ≤2/9.

## Protocol

Worlds `armc-world6` (B) and `armc-world7` (C) built by a
committed rewriter script; bijection maps stored with the
artifacts (analysis-side only). Runs: joint runner, binary =
current main build, bare `mxbai-embed-large`, tasks 2–10 only
(controls abstain by absence lane in all conditions; excluded
here, registered). Map-back artifacts replace handles with the
original ids (B: true map; C: true map applied to shuffled
handles — i.e. wrong objects) and are scored with the committed
`score.py` (body + object credit). Timeouts → INVALID, counted.
n=9: rates with denominators; per-task flips named.

## Reading

- H1 pass + control collapse ⇒ retrieval is structure-driven
  under renaming at this layer; opaque-handle UX (engine slice)
  is then safe to build on.
- H1 fail ⇒ naming dependency located per flipped task
  (BM25-over-names / semantic chunks are the candidate
  channels); the opaque slice must then address those channels
  or be scoped to surfaces that are invariant.
- H2 is secondary: invariance of the acted-on object is the
  claim; accuracy preservation is the guardrail.

## Amendment 2026-12-07 (dated, before any rerun)

Run 1 measured a confound, recorded before remedy: in condition
B all nine searches abstained (`no match`) — the absence lane's
code-surface vocabulary collapses when ids are renamed, so no
retrieval event occurred to compare. That is itself a naming
dependency, located in the absence lane. Remedy, registered
here before execution: (1) analyzer fix — abstain==abstain now
counts as agreement (task 6 in run 1); (2) an engine env
kill-switch `PHYSIS_ABSENCE_LANE=off` (part of the opaque
slice) so retrieval invariance can be measured with the lane
disabled; (3) conditions become A/B/C all with the lane OFF —
A is rerun (named world, lane off) as the new baseline; the
original lane-on joint artifacts remain the reference for the
run-1 finding. H1/H2/control bars unchanged, computed against
the lane-off baseline. H2's named-fulls baseline becomes the
lane-off A run's body fulls.

## Amendment 2 2026-12-07 (dated, before any B/C scored data)

Run 1b (lane-off, semantic-on) hit an instrument-cost wall: on
the renamed world every search/kilometre of chunk text changed,
so the copied embedding cache misses and the first search runs
the ~135k-chunk sweep (task 2 INVALID at the 600 s timeout; a
full sweep is ~2 h per world, ×2 worlds). No B/C scored data
exists yet. Amendment: conditions A/B/C all run with the
semantic lane disabled (no embedder env; lexical + graph lanes
only), A rerun as baseline under the same configuration.
H1/H2/control bars unchanged against the new A baseline.
Claim scope narrows accordingly: this registration now measures
lexical/graph retrieval invariance under renaming; semantic-lane
invariance is explicitly UNMEASURED (registered follow-up
requiring a sweep budget), as is model-side invariance.

## Amendment 3 2026-12-07 (dated, before v2 rerun)

Run 2's control invalidated itself: B and C agreed on 5/9 tasks
identically because document chunk entities escaped renaming —
their observation subjects use the `doc:` prefix, which the
rewriter's collector missed (snapshot renders them as
`document:` hits), and bare-path `::` mention forms survived
token rewrite. H1 bar (≥7/9) failed on run-2 numbers regardless;
the control's collapse requirement (≤2/9) was untestable under
the leak. Instrument fix, registered before the rerun: collector
adds `doc:`; token rewrite handles bare-path `::` heads; builder
now leak-scans its output (surviving mapped strings must be 0);
analyzer normalizes `doc:`→`document:` for comparison. Worlds
rebuilt, B/C rerun under amendment-2 conditions; A baseline
(laneoff2-named) reused. Run-2 artifacts are retained on the
runner host as invalid-control evidence, not scored.

## Amendment 4 2026-12-07 (dated, before v3 rerun)

Run 3 (doc: fix applied) still leaked: B and C mapped tops were
identical on 8/9 tasks with real symbol ids surviving — snapshot
derivation re-reads denotations from the copied `scan-index.json`
(file paths) regardless of the rewritten observations log.
Fix registered before rerun: renamed copies drop
`scan-index.json` (snapshot caches already dropped), forcing
derivation from rewritten observations only. `blobs/` stays
(content-addressed file bodies; if derivation still leaks
through blobs, the verdict records the instrument limit rather
than iterating further). H1 measured on this v3 rerun is the
registered result; runs 1–3 remain on record as instrument
findings (absence-lane surface, doc: coverage, derivation
auxiliaries — each a located naming-dependency channel).

## Amendment 5 2026-12-07 (dated, before v2 rerun)

Derivation-time renaming shipped (physis-next PR #575:
`PHYSIS_OPAQUE` load-time remap, salted handles). Registered
rerun: B = armc-world4 with `PHYSIS_OPAQUE=1`, C = same world
with `PHYSIS_OPAQUE=derange42`; lane off, semantic off; A =
existing laneoff2-named baseline. Analysis maps handles back
with universe-computed inverses (canonical for B; salted-true
for C as secondary; kind-shuffled salted inverse as the
control — agreement must collapse ≤2/9 for sensitivity).
H1 bar unchanged (≥7/9 vs A); H2 vs A body fulls (3 → ≥2).
This rerun replaces run-3 worlds (rewritten-row copies) as the
registered measurement; runs 1–3 stand as instrument findings.

## Amendment 6 2026-12-07 (dated, before semantic rerun)

Semantic-lane invariance (registered UNMEASURED in amendment
2) now measured directly: derivation renaming makes renamed
conditions cost one named world (no rewritten copies, no cold
135k sweep — single opaque search probed at ~110 s with warm
cache). Conditions: A = armc-world4 named, B =
`PHYSIS_OPAQUE=1`, C = `PHYSIS_OPAQUE=derange42`; lane OFF,
semantic ON (`mxbai-embed-large`, bare name). H1 bar unchanged
(≥7/9 acted-on agreement vs A, shuffled control ≤2/9); H2 vs A
body fulls. Analysis reuses `analyze_deriv.py` (same handle
maps as amendment 5). Claim scope: semantic+lexical funnel
ranking under identity renaming; model-side still separate.

## Amendment 7 2026-12-07 (dated, before rerun)

Mitigation for the amendment-6 channel, shipped as physis-next
PR #579: identity-free semantic composition. `Snapshot.opaque_ids`
(handle -> original) + `original_id` resolver adopted at all three
identity-parse sites (file-text symbol grouping, doc-body leg
filter, containing-file lift). Named-mode embedded texts are
byte-identical by construction (resolver = identity when the map
is empty), so A is rerun with the fixed binary and MUST reproduce
amendment-6 A tops (7/1/1 body); any A drift invalidates the
comparison and is reported as such.

Conditions identical to amendment 6 (A named rerun, B
`PHYSIS_OPAQUE=1`, C `PHYSIS_OPAQUE=derange42`; lane off,
semantic on, mxbai). H1 bar unchanged (≥7/9 vs A, shuffled
control ≤2/9); H2 vs A body fulls. Analysis: `analyze_deriv.py`;
scoring: body + object + exact-token as before.
