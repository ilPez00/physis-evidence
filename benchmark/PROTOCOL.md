# The four-arm benchmark protocol

Pre-registered comparison of context engines for coding agents, from the
design in the Physis/Gortex analysis chats and hardened by the arm-0 run.

**Rule zero: the ground truth is written before any engine run.** A task
sheet with answers is committed first; engine outputs may never edit it.

## Arms

| Arm | System | Note |
|---|---|---|
| A | bare LLM with ordinary repo access | if the author writes the ground truth, arm A is **contaminated** — score it only as an upper bound, labeled as such |
| B | Gortex (`gortex context --task ... --index <repo>`) | fresh index required: `gortex repos` must show the git head the tasks pin |
| C | Physis (`physis search` → `physis context <object>`) | the question→object step is a **counted tool call**; the world must be observed at the pinned revision |
| D | Gortex index feeding Physis context compilation | the integration seam — see [INTEGRATION.md](../INTEGRATION.md) |

Controls: same model (for arm A/D generation), same repository revision,
comparable token budget. World/index freshness is a precondition, not a
result: arm-0's pilot on a stale world produced all-abstentions at 7–20 s
embedder cold start — recorded as a protocol lesson, not a score.

## Task dataset

100 tasks across five categories, 20 each: architecture discovery, symbol
& dependency tracing, change-impact analysis, bug investigation,
refactoring & verification. Committed in `tasks/` as pre-registered sheets
(`architecture-discovery-01-10.md` is the first). A second, unrelated
repository is reserved for generalization testing.

## Metrics

| Metric | Why |
|---|---|
| accuracy | exact target named (partial credit recorded as partial, with the miss named) |
| recall | important information missed |
| precision | irrelevant information included |
| abstention | admits missing evidence instead of guessing — scored **positively** |
| context size | bytes that reached the consumer |
| tool calls | orchestration cost, counted honestly (question→object = 1 call) |
| latency | wall time |
| human correction time | work left over |
| regression rate | did proposed changes break anything |
| **discovery transfer rate** | previously discovered mechanisms helping a different task or repository — the real intelligence-multiplication measure |

## Pre-registered failure conditions

1. The combined arm (D) must not have worse accuracy than the best
   standalone arm.
2. No arm may conceal unresolved evidence conflicts.
3. The evidence-bearing arms must reduce human investigation time on at
   least some substantial tasks.
4. Provenance must survive into the answer (the answer can cite its
   sources).
5. Additional infrastructure cost must be justified by measurable
   improvement.

A larger context window or more tool calls does not count as improvement.

## Run discipline

- Every run writes `runs/<date>-arm<X>-task<NN>.md` with the raw output,
  latency, bytes and tool calls, before any scoring.
- Scoring happens in a separate pass (`score.py`), never inline — the
  scorer sees outputs and ground truth, not the run command.
- Invalid runs (stale index, crashed host, wrong binary) are recorded as
  invalid with the reason. Nothing is silently dropped.
- One task, one phrasing proves little: conclusions only from aggregates,
  with per-task receipts linked.

## Status

- [x] Protocol written
- [x] Tasks 1–10 pre-registered (architecture discovery)
- [x] Arm 0 ground truth measured (see `RUNS-arm0.md`)
- [x] **Arm B scored on tasks 2–10** (`scored-2026-12-06-armB.csv`):
      **1 full / 2 partial / 5 miss / 0 abstentions** (12.5% full,
      25% partial, 62.5% miss) — median latency ~0.75 s, 2.2–5.8 KB
      briefings, one tool call each. The scorer decided every cell from
      the raw artifacts.
- [x] Arm C partial: fresh world on the same repo (854 files observed,
      world exported with constraints)
- [x] Arm D existence proof: both graphs loaded into ONE Relate store;
      the cross-graph query joins a Gortex structural row with the
      Physis evidence row for the same file (54/54 files overlap after
      prefix alignment)
- [ ] Tasks 11–100
- [ ] Arm A in a clean session (uncontaminated)
- [x] Arm C first run recorded + CORRECTED: pipeline 0/6 (search abstains), context-step oracle bound 4/6 — the question→object step is the actionable gap
- [ ] Arm C scored after search earns the question→object step
- [ ] Arm D scored
