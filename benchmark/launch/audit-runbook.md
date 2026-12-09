# The Reality Audit — runbook (v0)

Fixed-scope diagnostic · proposed price €1.5–3k · time-boxed 5 working
days · delivered on the customer's machine or a private workspace — their
data never leaves it. The price is a proposed experiment, not a validated
number; a contract sets the real one.

Companion documents: [positioning](positioning.md) · [rehearsal receipt](audit-rehearsal.md) ·
[RealityPatch v0 spec](../spec/realitypatch-v0.md)

---

## The offer, in one paragraph

We map how one selected engineering change affects your existing data and
operations: the dependency map, the inconsistencies, the stranded
commitments, the candidate actions — each item carrying its evidence — and
we demonstrate one controlled, verified change against a copy of your
world. We do not replace your ERP, PLM, CAD or MES. We do not take your
data anywhere. You keep the world model and its log afterwards; it is an
append-only file you can audit line by line.

## What the customer provides (day 0, fixed list)

1. **Exports, read-only**: BOM or component list, inventory/stock levels,
   supplier list, open purchase orders, and one change they are
   considering (a discontinued part, a supplier switch, a line move).
   CSV or spreadsheet exports are enough — whatever their systems already
   produce.
2. **One named decision-maker** who can answer identity questions
   ("is ACME S.p.A. the same vendor as Acme Industries?") for at most
   60 minutes across the week.
3. **A laptop or server** with ~2 GB free where the engine runs locally.
   No cloud account, no data upload, no agent with internet access during
   the audit.

## The five phases (each with its engine verbs and exit criterion)

### Phase 1 — Observe (day 1)
- `physis observe` / connector ingest over the exports: every row becomes
  an observation with provenance — source, timestamp, sequence. The log is
  append-only; nothing is inferred silently.
- **Exit criterion**: the receipt counts what was parsed, accepted and
  refused. A refused row is named, not dropped. The customer signs off on
  the count.

### Phase 2 — Understand (day 2)
- Identity resolution pass: duplicate or ambiguous entities are surfaced
  as contradictions — named, kept, never merged silently.
- BOM / dependency edges declared through the admission boundary
  (`physis declare`): every edge that enters the model carries the
  observation sequence that established it. Every refusal is a record.
- **Exit criterion**: the fold's counts reconcile — entities, edges,
  named refusals — and the customer recognizes their own structure in the
  graph summary.

### Phase 3 — The impact walk (day 3)
- The selected change is posed against the world: `physis graph-at`,
  `object relations`, and the impact walk name every assembly, product,
  work instruction and **open purchase order** that depends on the
  affected component — directly and transitively, each hop citing its
  evidence.
- **Exit criterion**: the dependency map is complete at the depth the
  data supports; unknowns are stated as unknowns, with what would be
  needed to close them.

### Phase 4 — The economics (day 4)
- Substitution/action plans priced from the customer's own rows: stock
  coverage against lead time, stranded open-order value, per-plan annual
  delta — including the second-order costs (adapters, requalification)
  that make the "cheap" option expensive.
- **Exit criterion**: every figure traces to an observation. The report
  states which plans are evidence-supported and which rest on assumptions
  the data cannot yet carry.

### Phase 5 — The controlled change (day 5)
- One change executed against a **copy** of the world via a RealityPatch:
  plan → apply → verify, the receipt showing per-operation status,
  compensation honesty, and the postcondition checks that passed.
  Read-only audits end here for cautious buyers; the executed change is
  what separates an audit from a report.
- **Exit criterion**: the patch's receipt is reproducible from the
  artifact and its stage log alone — the customer's own auditor can
  replay it without us.

## The deliverables (what €1.5–3k buys)

1. The world model: the append-only log + the folded graph (theirs to
   keep, inspectable without us).
2. The dependency map for the selected change, every hop cited.
3. The contradiction/opportunity list: duplicated identities, stranded
   open orders, single-source dependencies, unowned responsibilities —
   each with its evidence sequence.
4. The priced plan comparison for the change they named.
5. One executed, verified change on a copy, with a replayable receipt.
6. A one-hour walkthrough recorded on their side.

## What the audit deliberately does not include

- Writeback to their production systems (that is the Change Pilot tier —
  a real integration, preview/approval/verification, priced separately).
- Predictive forecasts. The projection verb exists and labels its output
  `PREDICTED, unverified`; an audit does not sell foresight it cannot
  verify on held-out data.
- Any claim about what their data means beyond what the rows support.

## The credit

The full audit fee is credited against a Change Pilot booked within 60
days. The audit is the ladder's first rung because it monetizes the
moment a buyer sees their own operation as a navigable world with
receipts — and it is bounded: fixed inputs, fixed phases, fixed price.

## Why this is safe to sell before the platform is finished

Because the audit runs on what is already gate-green: the observation and
admission path, the declared-relation lanes, the impact walk, the export,
and the RealityPatch vertical (protocol, CLI and MCP verbs, five gates
green on the file domain). Everything the audit promises, the record
shows working — including the failures. That is the pitch: the audit's
deliverables are auditable, which is the entire point.
