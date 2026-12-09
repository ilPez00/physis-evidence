# Reality Audit — messy-data rehearsal receipt (v0)

2026-12-10, run on the MESSY fixture (`demos/manufacturing/messy/` in
the engine repo) on air. Purpose: prove the runbook's honesty claims
survive real-world mess — the clean rehearsal (audit-rehearsal.md)
proved the phases are executable; this one proves they stay honest when
the customer's exports are dirty. Companion: [runbook](audit-runbook.md).

## The fixture: 8 named quirks across 5 files

Duplicate component rows with conflicting stock (480 vs 455), renamed
headers (`Part No`, `Cost/EUR`, `Stock On Hand`), comma decimals,
negative stock, trailing whitespace inside an id, missing lead times,
an unknown vendor code (`ACME-IND`) plus a lowercase variant (`acme`)
— the runbook's own identity question, planted — a duplicate BOM edge
(qty 2 vs 3), a `2 pcs` quantity suffix, an orphan PO component
(`PN-9999` no other export lists), an orphan parent assembly
(`ASM-13`), a byte-identical duplicate PO row, and a DD/MM/YYYY date
among ISO dates.

## Phase results

| Phase | Runbook promise | Result | Evidence |
|---|---|---|---|
| 1 Observe | parsed/accepted/refused counts signed off | **PASS** — 38 parsed: 23 accepted, 5 accepted-with-quirk, 3 conflicted, 9 identity-question, 0 refused | the seeder's receipt table, printed per file |
| 2 Understand | edges declared through the boundary, refusals named | **PASS** — 10/10 BOM edges declared, 0 refused (the orphans exist as data rows, so the lanes admit them — the orphanhood is a data fact, not an edge refusal) | rehearse.sh phase-2 output |
| 2b Contradictions | duplicates surfaced as contradictions, never merged | **PASS** — 3 conflicts cited by seq (component stock 480-vs-455 at seq 6, BOM qty 2-vs-3 at seq 21, duplicate PO at seq 36); 9 identity questions cited by seq and BLOCKED on the decision-maker | the log itself, grepped in the receipt |
| 3 Impact walk | every dependent named, each hop cited | **PASS** — four assemblies walk from PN-1042, including the orphan parent ASM-13 with its `??` line; the report must state the incompleteness | `object relations` output |
| 4 Economics | every figure traces to a row; assumptions named | **PASS** — coverage presented as a BAND (3.79–4.0 weeks: the export says both 480 and 455; the decision moves it 0.21 weeks); stranded open-PO (600 units) computable now; plan C's cost BLOCKED on the ACME-IND identity; the plans wait on the duplicate qty | messy_economics.py output |
| 5 Controlled change | corrected exports produced on a copy, never the originals | **PASS** — the duplicate BOM edge dropped on a copy (10 → 9 rows) with both SHA-256 digests in the receipt; the blocker recorded as IDENTITY, not mechanics | dedup_bom.py output |

## What the rehearsal taught (three findings, all fixed or recorded)

1. **Native-int props tear the log for the reader.** The first run's
   seed emitted `stock: 480` as a JSON number; the reader's parse failed
   and every subsequent append was refused as a torn tail ("append
   refused without deleting evidence" — the guard held, the fixture was
   wrong). The props are string-valued by contract; the seeder now
   stringifies and says why. A real integration hazard, caught by the
   rehearsal, not by a customer.
2. **The band, not the average.** Two conflicting stock rows do not
   produce a stock figure; they produce a coverage interval and a named
   decision. This is the runbook's "assumptions the data cannot yet
   carry" exit criterion, now demonstrated on real-shaped dirt.
3. **Identity questions block, loudly.** Nine rows across two files are
   marked `identity_question` with seqs. The sixty decision-maker
   minutes the runbook promises to budget are exactly these rows; the
   rehearsal shows the audit cannot proceed past phase 4 without them —
   which is the honest sales conversation, not a weakness.

## The pre-flight verdict

The runbook is executable end to end on dirty exports with today's
verbs. The engine's failure modes on this fixture were: refuse loudly
(torn-tail guard), surface contradictions with seqs, and stop at the
identity boundary. Nothing silently merged, averaged, guessed, or
dropped. The first buyer conversation can proceed on this evidence.
