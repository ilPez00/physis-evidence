# Rename-invariance results (2026-12-07)

Execution of `PREREG-2026-12-07-rename-invariance.md` including
amendments 1–4 (each dated in the preregistration before its
rerun). Final protocol: absence lane OFF, semantic lane OFF
(lexical/graph lanes), conditions A (named) / B (renamed) /
C (deranged bijection), tasks 2–10, world `armc-world4` copies
(entity ids → `Ω-%06d` handles, 103,870 entities).

## Instrument history (each failure located a channel)

1. **Run 1 (lane on):** all B searches abstained — the absence
   lane's code-surface vocabulary collapses under renaming.
   Naming dependency №1: the lane's surface.
2. **Run 1b (lane off, semantic on):** cold embedding sweep on
   renamed chunk texts (~2 h/world; task 2 INVALID at timeout).
   Semantic-lane invariance left UNMEASURED by amendment 2.
3. **Run 2 (doc: leak):** document chunks escaped renaming via
   the `doc:` subject prefix; B≡C on 5/9. Fixed (amendment 3).
4. **Run 3 (derivation leak):** snapshot derivation reconstructs
   real ids (`symbol:…::name`) from content/blobs regardless of
   the rewritten observations log and dropped scan-index;
   B≡C mapped tops identical on 8/9. Per amendment 4 the
   iteration stops here: the leak is the finding.

## Final numbers (run 3 worlds, lane/semantic off)

| Measure | A named | B renamed (mapped) | C deranged (mapped) |
|---|---|---|---|
| Acted-on object = A | — | 1/9 | 1/9 |
| Body credit full/partial/miss | 3/4/2 | 2/3/4 | — |
| Object credit full/partial/miss | 1/1/7 | 0/2/7 | 0/2/7 |

Per-task flips (B vs A): tasks 2–9 all differ (A tops are
documents under lexical-only retrieval; B/C tops are the same
derived symbols in both worlds); task 10 agrees.

## Verdicts

- **H1 (≥7/9 invariance): FAIL — 1/9.** And the control is
  insensitive as an instrument: C also agrees 1/9 (≤2 bar met
  numerically) but B and C artifacts are mapped-identical, so
  the derangement cannot distinguish invariance from
  non-renaming. The honest headline is the channel list below,
  not the 1/9 alone.
- **H2 (body fulls ≥ named−1): PASS — 2 ≥ 3−1** (exact bound).
  Object credit stays at floor in both (1/9 → 0/9).

## Located naming-dependency channels

1. Absence-lane vocabulary surface (built from id-bearing
   surfaces; collapses under renaming).
2. Snapshot derivation: symbol/file entity ids are
   reconstructed from content/blobs — renaming the observations
   log alone does not rename the derived graph. Any opaque
   runtime must rename at derivation/index time, not by
   rewriting stored rows after the fact.
3. Lexical ranking itself was not isolated: B/C retrieval is
   body-text-driven and identical across worlds, so lexical
   invariance of *ranking* remains unmeasured until channel 2
   is closed.

## Claim scope

Lexical/graph retrieval on this world and binary. Semantic-lane
and model-side invariance: UNMEASURED (registered follow-ups).
The engine change this bench motivated (`PHYSIS_ABSENCE_LANE`
switch, PR #574) and the handle verbs shipped; the derivation
channel is the registered next slice for the opaque programme.

---

## Amendment 5 execution — derivation-mode rerun (2026-12-07)

Derivation renaming shipped meanwhile (PRs #575/#576:
`PHYSIS_OPAQUE` load-time remap + path side-map + label
preservation; the first cut broke retrieval because bodies
resolve through ids and labels carry the corpus — measured and
fixed in-test). Rerun under amendment 5: B = armc-world4 +
`PHYSIS_OPAQUE=1`, C = `PHYSIS_OPAQUE=derange42`, lane/semantic
off, A = laneoff2-named baseline. Universe-computed inverses
(103,974 entities).

| Measure | A named | B renamed | C true-salt | C shuffled (control) |
|---|---|---|---|---|
| Acted-on object = A | — | **8/9** | 8/9 | 0/9 |
| Body full/partial/miss | 3/4/2 | 2/5/2 | 2/5/2 | — |
| Object full/partial/miss | 1/1/7 | 1/0/8 | — | 0/0/9 |

- **H1: PASS — 8/9 ≥ 7.** The one DIFF (task 10) is a universe
  map gap (test-kind entity handle absent from the analyzer
  universe; its snippet names the same test A acted on) —
  counted DIFF conservatively.
- **Control: sensitive — 0/9 ≤ 2** under kind-shuffled inverse.
- **H2: PASS at exact bound — body 2 ≥ 3−1.** C-true accuracy
  identical to B (2/5/2): ranking is salt-invariant.

Reading: with renaming at derivation (ids renamed in the
snapshot itself, bodies/labels intact as evidence), lexical/
graph retrieval acts on the same objects under renamed
identity. The earlier FAIL was an instrumentation boundary —
post-hoc row rewriting cannot rename a derived graph; load-time
remap can. Remaining unmeasured: semantic lane (sweep budget),
model-side invariance, and every surface that still parses ids
for paths besides BM25 `file_body` (GUI/MCP sites degrade to
handles under opaque mode, by design choice recorded in #576).

---

## Amendment 6 execution — semantic lane (2026-12-07)

Same derivation conditions, semantic lane ON (lane off):
A = named baseline rerun, B = `PHYSIS_OPAQUE=1`, C =
`PHYSIS_OPAQUE=derange42`; universe inverses as amendment 5.

| Measure | A named | B renamed | C true-salt | Control |
|---|---|---|---|---|
| Acted-on object = A | — | **3/9** | 3/9 | 0/9 |
| Body full/partial/miss | 7/1/1 | 0/6/3 | — | — |
| Object full/partial/miss | 2/3/4 | 0/1/8 | — | — |

Agreement pattern is exact: SAME on the three document tasks
(5, 8, 9), DIFF on all six code tasks (2, 3, 4, 6, 7, 10);
B and C-true agree task-for-task (salt-invariant ranking).

- **H1 (≥7/9): FAIL — 3/9. H2 (body ≥ A−1): FAIL — 0 vs ≥6.**
  Control sensitive (0/9).
- **Channel located:** semantic chunk text for code entities
  is name-bearing (ids/labels dominate the embedded text), so
  renaming identity shifts embeddings and ranking; document
  chunks are prose-dominated and invariant. Accuracy loss is
  not a ranking shuffle among equals — body fulls collapse
  7→0 while partials absorb the mass (0/6/3): the renamed
  pipeline retrieves *nearby* evidence, not the answer.

Claim scope: semantic funnel on this world/binary/model.
Mitigation direction (registered, not built): semantic chunk
composition that separates identity text from evidence text
(embed bodies/signatures, keep ids out of the embedding), then
re-measure under this same preregistration as amendment 7.

---

## Amendment 7 execution — identity-free semantic (2026-12-07)

Fix shipped as physis-next PR #579 (`Snapshot.opaque_ids` +
`original_id` resolver at the three identity-parse sites).
Same protocol as amendment 6; A rerun reproduced amendment-6 A
tops exactly on all 9 tasks (prereg validity condition met).

| Measure | A named | B renamed | C true-salt | Control |
|---|---|---|---|---|
| Acted-on object = A | — | **7/9** | 7/9 | 0/9 |
| Body full/partial/miss | 7/1/1 | 7/1/1 | — | — |
| Object full/partial/miss | 2/3/4 | 1/2/6 | — | — |

- **H1: PASS — 7/9 ≥ 7.** **H2: PASS — body fulls preserved
  exactly (7 = 7 ≥ 6).** Control sensitive (0/9); B≡C-true
  task-for-task (salt-invariant).
- Remaining DIFFs: task 3 (`observation_lock` — B top's snippet
  names the same fn; handle absent from analyzer universe,
  counted DIFF conservatively) and task 6 (B picks the *test*
  entity sibling where A picks the symbol — a kind-level
  near-miss, body still full-credit).
- Evolution across amendments: lexical/graph 8/9 (amend. 5) →
  semantic unfixed 3/9, body 7→0 (amend. 6) → semantic fixed
  7/9, body 7→7 (amend. 7). The semantic lane is now
  identity-invariant at the registered bar on this world.

---

## Universe correction 2026-12-08 (instrument fix, post-hoc, disclosed)

`analyze_deriv.py` built its entity universe from per-kind
`object list` output — which truncates at 50 rows per kind
(15,892 symbol matches, `truncated=true`, measured). Handles
whose originals appeared neither in those 50 rows nor as
observation subjects stayed unmapped and counted DIFF. Fix:
universe now unions snapshot-cache entity ids (71,673).
Re-analysis is monotone (unmapped→mapped: DIFF→SAME or stays
DIFF), so corrected agreements are upper bounds of the
originals, never manufactured:

| Amendment | B agreement (orig → corrected) | C-true | Control | Body B |
|---|---|---|---|---|
| 5 (lexical/graph) | 8/9 → **9/9** | 9/9 | 0/9 | 2/5/2 (unchanged) |
| 6 (semantic unfixed) | 3/9 → 3/9 | 3/9 | 0/9 | 0/6/3 (unchanged) |
| 7 (semantic fixed) | 7/9 → **9/9** | 9/9 | 0/9 | 7/1/1 (unchanged) |

Amendment 6 unchanged at 3/9 under the corrected instrument —
the fix resolves mapping gaps, it does not create agreement.
Original verdicts above stand as-first-measured; this section
supersedes only the agreement counts.
