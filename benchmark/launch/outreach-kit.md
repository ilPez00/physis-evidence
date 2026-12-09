# The outreach kit — the leave-behind and the first 20 minutes

2026-12-10. Everything the product story needs for a first contact, in
one page. The assets are all shipped and receipted; this document is the
order they are used in.

## The one-line offer (Italian, the words the strategy doc tested)

> Ti verifico un'affermazione sul tuo repo — gratis, in 24 ore, con una
> ricevuta che il tuo team riverifica da solo, offline.

The live page for it: **https://ricevuta-vera.sandboxes.club** (the
form lands in the private inbox; one free claim per person, the product
in miniature, not a teaser).

## The leave-behind (what a prospect receives after the first call)

1. **The industrial casefile** — `demos/manufacturing/` +
   `demos/industrial-casefile.sh` in the engine repo: a discontinued
   component, the dependency impact through the graph, three priced
   substitution plans, the "cheap" one expensive by adapter cost. One
   meeting to understand.
2. **The audit runbook** — `benchmark/launch/audit-runbook.md`: the
   five phases, the fixed day-0 input list, the exit criteria the
   customer signs off, what €1.5–3k buys, what it deliberately does
   not include.
3. **Both rehearsal receipts** — `audit-rehearsal.md` (clean fixture,
   all five phases PASS) and `audit-rehearsal-messy.md` (dirty
   exports: 3 conflicts cited by seq, 9 identity questions blocked on
   the decision-maker, the economics a band not an average). The
   second one is the differentiator: the tool was rehearsed on dirt,
   and the receipt shows the failure modes are refuse-loudly and
   stop-at-identity, never silently merge.
4. **The RealityPatch spec** — `spec/realitypatch-v0.md` in the public
   evidence repo: the protocol the controlled change runs on.
5. **The claim library** — 64 measured claims across four stacks with
   the replay checker; the proof the audits repeat without heroics.

## The cold message (7 lines, Italian — unchanged from the tested text)

Ciao [nome] — hai scritto che [osservazione specifica sul loro post/repo].
Ho fatto girare una verifica sul tuo repo: [claim] risulta [esito], seq [n].
Deterministico, offline, senza modelli.
Non vendo correzioni. Produco una ricevuta sigillata che il tuo cliente riverifica da solo.
Se ti serve prima della consegna, il primo claim lo faccio gratis: https://ricevuta-vera.sandboxes.club
Se non serve, ignora pure.

Two follow-ups only (day 3, day 10), one line each, then stop.

## The 60 decision-maker minutes (what they are for, precisely)

The messy rehearsal quantified it: nine `identity_question` rows across
two files, three `conflicted` rows. The audit cannot pass phase 4
without those answers — which is the honest scoping call, made in
advance, with the seqs to point at.

## What is NOT in the kit (deliberate)

- No forecasts sold: the projector labels every step
  `PREDICTED, unverified` (receipt: p20-replay.md — learned 4/5 vs
  referee 3/5, and the verdict says so).
- No writeback: that is the Change Pilot tier, priced separately.
- No "nobody does provenance": the copy rule — everyone claims
  provenance; here is the part none of them can show.

## Blocking issue recorded 2026-12-10: CI billing

The physis-next hosted CI has failed all week at 3 s with
"recent account payments have failed or your spending limit needs to be
increased" — operator action (GitHub billing), or register a
self-hosted runner on omo (the gh token lacks the admin scope to do it
from here). The code itself is green: the full CI-equivalent gate
(fmt → clippy -D warnings → workspace tests) ran on omo in lieu; the
one real drift it found (fmt across 29 files + two lints) is landed as
PR #642. Commercial-release workflows are blocked by the same billing
until then.
