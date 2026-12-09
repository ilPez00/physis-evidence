# Reality Audit — rehearsal receipt (v0)

2026-12-09, run on the manufacturing fixture (`demos/manufacturing/` in
the engine repo) on a clean remote host. Purpose: prove the runbook's
phases are executable with today's engine verbs **before** the first
buyer conversation, and record every gap honestly.

## Phase results

| Phase | Runbook promise | Result | Evidence |
|---|---|---|---|
| 1 Observe | parse/accept/refuse counts signed off | **PASS** — 28 observations seeded, receipts printed | world-demo + mfg-casefile receipts v1/v2 |
| 2 Understand | edges declared through the admission boundary, refusals named | **PASS after an engine change** — the first run refused all 9 BOM edges because the lane taxonomy had no manufacturing shapes; the adapter earned its lanes (REQUIRES += assembly/component, po/component; CONTAINS += product/assembly) and the second run admitted 9/9 | mfg-casefile-receipt2.txt |
| 3 Impact walk | every dependent object named, each hop cited | **PASS** — the walk named the three assemblies REQUIRING the discontinued valve, as the fold admits them | same |
| 4 Economics | every figure traces to a row | **PASS** — coverage 4.0 weeks, stranded PO EUR 7,440, plan deltas +6,240 / +16,224 / +31,200 EUR/yr, the adapter effect making the "cheap" option expensive | plans.py output, in the receipt |
| 5 Controlled change | one change executed on a copy, receipt replayable | **PASS** — the corrected BOM export (plan A: ASM-7B PN-1042 → PN-2001) applied as a RealityPatch: `AppliedComplete` → `verified`, exit 0, compensation named (undo transaction), wall time < 1 s | this rehearsal |

## What the rehearsal changed

1. **The lane extension was forced by the procedure, not invented.** The
   audit requires BOM edges; the taxonomy had none for them; the adapter
   earned them through the same gate every other adapter uses. This is
   the intended growth path, exercised.
2. **Phase 5's "controlled change" is defined concretely**: the corrected
   export files the customer's own systems would ingest — produced by a
   verified patch with a replayable receipt, not by hand-editing.
3. **The EQUIVALENT_TO gap is now a named runbook item**: the substitution
   plans cite cost/lead/adapter data, but the *pin-compatibility claim*
   behind plan A is declared nowhere — the lane is deliberately empty
   until a bench check exists. The audit report must present plan A as
   "pending bench verification", or the audit overclaims.

## Honest gaps (the runbook promises these only after they exist)

- Phase 5 executed on the fixture's exports (files). A patch against a
  *live customer system* is the Change Pilot tier, not the audit.
- Identity resolution (duplicate vendors) is currently manual adjudication
  recorded as contradictions; no automated merge exists or is claimed.
- Multi-site/federated worlds, SLAs, writeback — Pilot and Enterprise
  tiers, not this runbook.

## Verdict

The runbook is executable as written, with one engine change forced and
absorbed inside the rehearsal. The next rehearsal should run on a
*customer-shaped* dataset (messier exports, duplicate identities) before
the first paid engagement.
