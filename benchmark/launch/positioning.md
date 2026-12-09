# Positioning — the machine people feel stupid for operating without

Written 2026-12-09. Every number in here is clickable — the proof pack at
the end cites where each one lives. The copy rules hold: never "nobody does
provenance" (always "everyone claims provenance; here is the part none of
them can show"), no certification language, no head-to-head claims against
products we have not run.

---

## The one sentence

**Physis is the layer between an intention and a side effect that can prove
what actually happened.**

Everything else — the world model, the graph, the agents, the connectors —
exists to make that sentence true at scales where guessing stops being
acceptable.

## Why now (the fear, stated once, with the citation)

EY's December 2026 survey of 1,754 senior leaders at organizations already
running AI agents: **99% reported an agent failure or near miss in the
previous year**; **53% reported a significant incident** (data exposure,
privacy, an incorrect action taking effect); **fewer than half of CEOs said
they could immediately halt an agent** when something went wrong.

Read that again as a buyer: the industry has shipped actions it cannot halt,
let alone verify. Every competitor in this wave is selling more agency.
The unbought category is the thing that makes agency *insurable*: what did
it intend, what was it authorized to change, what actually changed, and
show me the receipt.

Physis does not sell trust. It sells **the end of having to trust**.

## The felt deficiency (why people feel stupid without it)

Nobody feels stupid for lacking a graph database. People feel stupid in
meetings where these questions are asked and nobody can answer:

- "What depends on this?" — answered by walking the graph, by hand, badly.
- "Who changed this, when, based on what?" — answered by nobody.
- "Did the change actually happen everywhere?" — answered with "I think so."
- "If this supplier disappears, what breaks?" — answered with a shrug.

Physis makes each of those **one command with a receipt**:

```
$ physis query "what depends on PN-1042"        # the graph, with evidence_seqs
$ physis subject ext:ecb-fx:fx:EUR:USD          # every fact, its source, its seq
$ physis export-relate --until-seq N            # the world, as checkable data
$ physis project --subject ... --horizon 24h    # PREDICTED, unverified — labelled
$ physis search "which module implements X"     # or an honest ABSTAIN
```

The last line is the brand: **the system that says UNKNOWN instead of
guessing**. Measured: five negative-control questions about subsystems that
do not exist, absence-proven before any run — all five abstain. The one
recorded failure mode (confident answers about absent things) was caught,
replicated, and fixed inside the contest period, with the fix's receipt
published. That is the anti-demo every "agentic" vendor cannot show.

## The ambition ladder (each rung sells, each rung exists)

| Rung | What the buyer gets | The existing asset it stands on |
|---|---|---|
| **Reality Audit** (€1.5–3k, fixed scope — [runbook](audit-runbook.md)) | A world model of THEIR operation from their own exports: dependency map, inconsistencies, orphaned responsibilities, opportunity list — each item with its evidence | observe → world → lens → context, the verified core loop |
| **Change Pilot** (€5–15k) | One real change, selected by the buyer, executed with preview → authorization → staged apply → re-observe → **verify**, partial-failure handled honestly | action receipts, append-only history, bounded execution, compensation-refusing rollback |
| **Change OS** (subscription) | The loop institutionalized: drift monitoring, agent proposals through the same gate, earned autonomy levels | MCP surface, agent ecosystem, the P20 projection contract (pre-registered) |
| **The moat** | The **Change Knowledge Graph**: three years of "what we tried, under what preconditions, what it cost, what actually happened" — a machine-readable operational memory nobody can replicate without living the same history | the append-only log is already this, row by row |

The audit is the wedge because it monetizes the **feeling**: the first
meeting where the buyer sees their own operation as a navigable world with
receipts is the meeting where "we should probably have this" stops being
architecture praise and starts being budget.

## The two-headed distribution (same engine, two buyers)

1. **Industrial change propagation** — a component is discontinued; every
   assembly, purchase order, work instruction and stock location that
   depends on it is discoverable, and a substitution plan carries cost,
   impact and unresolved conditions per alternative. Read-only first,
   buyer's exports first, writeback only through the systems they already
   trust. The buyer is a factory manager; the demo is self-explanatory.
2. **The agent control plane** — every consequential agent action passes
   `observe → query → propose → apply → verify`. The agent proposes; Physis
   resolves the target, checks authority, computes impact, stages the
   patch, verifies the outcome. Five public verbs; hundreds of internal
   capabilities stay behind them. This is global developer distribution
   riding the MCP surface that already ships.

Both buyers are buying the same sentence. That is the compounding trick.

## Earned autonomy (the governance answer nobody is shipping)

No global "autonomous mode" switch. Per action class, authority is earned
by demonstrated performance on the record:

- **L0** observe only · **L1** propose · **L2** execute reversible, verified
  · **L3** execute after human approval · **L4** known changes with canary
  + automatic verification · **L5** continuous within declared constraints.

The receipts make the promotion mechanical: an action class earns a level
when its verification predicate has passed N times and its failure modes
are on the record. When the auditor asks "why could the agent do that?",
the answer is a citation, not a policy memo.

## The proof pack (every line clickable, logged out)

- The pre-registered four-arm benchmark, ground truth written before any
  engine run, mechanical scorer: **4 full / 3 partial / 2 miss / 0
  abstentions, ~43 s, 2 tool calls** — with the failures published.
  https://ilpez00.github.io/physis-evidence/
- Five negative controls, all abstaining, replicated. Same page.
- Scale, measured: **272,014 observations → 86 MB Cypher → 71,673-node
  Relate graph in 78 s**, every node carrying `evidence_seqs`.
- The live world demo: four public feeds ingested with honest receipts;
  natural-language questions answered from the ingested world; a
  projection labelled `PREDICTED, unverified`; an abstention on a missing
  prop; a run that completed with two of four feeds returning 503 and said
  so. Receipts v1–v5 in the public record.
- The commercial binary: download, run, and it reports its license state
  honestly before it does anything. https://github.com/ilPez00/physis-evidence/releases/tag/v1.10.0-mcp

## What we never say (these rules are the brand)

- No "nobody does provenance". Everyone claims it; the demo shows the part
  none of them can show — click any number back to its run artifact.
- No certification language, no head-to-head against products we have not
  run, pricing stated as proposed experiments until a contract validates one.
- No capability without its measured limit in the same sentence. The
  audience that pays for this product is the audience that reads the limits.

## The metric that governs the roadmap

**Verified value delivered per unit of human effort.** Not features, not
benchmarks for their own sake, not star counts. Every roadmap item must
name the change it makes safely completable, or it waits.
