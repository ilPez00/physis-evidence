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
