# physis-evidence — the evidence log that never rewrites history

> **Benchmark scoreboard (pre-registered, mechanically scored):** [benchmark/scoreboard.html](https://ilpez00.github.io/physis-evidence/) · **The engine (Apache-2.0):** [github.com/ilPez00/physis-engine](https://github.com/ilPez00/physis-engine)

**Three crates, one idea:** every fact anyone (human, agent, sensor) reports
becomes an append-only observation with a sequence number and provenance.
Corrections never delete anything — they supersede. The world is the
*deterministic fold* of that log, so the same bytes always rebuild the same
state, and every answer can cite the exact observations it came from.

This is the core of [Physis](https://github.com/ilPez00/physis-next)
(private, larger engine): the observation model (`physis-kernel`), the
append-only store (`physis-store`) and the shared runtime knobs + `Env`
provider (`physis-config`) — 172 tests, Apache-2.0, no database, no server,
no LLM.

```text
appended #0
appended #1 superseding #0
log replays deterministically: 2 observations
#0 by "agent" subject="note:alice:success"
#1 by "agent" subject="note:alice:failure"
both the claim and its correction remain in the log
```

```sh
cargo run -p physis-store --example provenance   # the mechanics
cargo run -p physis-store --example why          # the whole story: two agents disagree
```

[![CI](https://github.com/ilPez00/physis-evidence/actions/workflows/ci.yml/badge.svg)](https://github.com/ilPez00/physis-evidence/actions/workflows/ci.yml)
![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)

## Quickstart

```toml
[dependencies]
physis-kernel = { git = "https://github.com/ilPez00/physis-core" }
physis-store  = { git = "https://github.com/ilPez00/physis-core" }
```

```rust
use physis_kernel::observation::Observation;
use physis_store::log::append_observation;
use physis_store::StorePaths;

let paths = StorePaths::for_tree(&root);          // <root>/.physis-next/
let obs = Observation::new("agent", "note:alice:success")
    .with_body("deployed v1.2; smoke tests green")
    .by("agent:ci-bot");
let saved = append_observation(&paths, obs)?;     // seq-assigned, locked
```

What you get:

- **Append-only JSONL** observations and events with monotonic seq under a
  file lock — safe for multiple writers, no server to run.
- **Deterministic replay**: the world is a fold of the log; snapshots and
  revisions reconstruct byte-for-byte.
- **Corrections as records**: `supersedes` links, competing revisions kept
  and visible, retract-by-control-event (retire/purge) — nothing is
  silently rewritten.
- **Provenance everywhere**: source, actor, timestamp, evidence seq span
  on every node and edge of anything derived from it.

## How this differs from Gortex — in detail

[Gortex](https://github.com/zzet/gortex) is a good tool, and this is not a
dunk: it indexes a codebase into a **structural graph** (symbols, files,
relations) and generates targeted context for coding agents. We ran both
engines over the same repository at the same commit and measured. The
difference is not better-or-worse; it is **two different objects**:

| | Gortex | physis-core |
|---|---|---|
| **What it is** | a *code-intelligence* engine: parse a repo, answer "what is this code" | an *evidence* engine: record what anyone claimed or observed about anything, and fold it into a world |
| **Input** | source files (it parses code) | anything with a source: agents, CI, sensors, humans, other tools |
| **Write model** | index rebuilt as code changes | append-only; the log IS the product; nothing is ever mutated |
| **Time** | current snapshot of the repo | first-class: seq windows, as-of reads, valid_from/valid_until, tombstones |
| **Disagreement** | n/a — code has one truth | kept: superseded claims, contradictory evidence and named refusals all stay readable |
| **Failure shape** (measured) | confident wrongness: returns plausible-but-wrong symbols with no uncertainty marker | named abstention: "absence of evidence, not evidence of absence" |

**The measurement.** Same repo, same commit, one architecture question —
*"How does physis.remember validate its arguments and what does it
return?"* (ground truth: the MCP handler in
`crates/physis-mcp/src/tools/areas/memory.rs`):

- Gortex v0.64.12, fresh index: 7.3 s, 5.4 KB briefing, **missed the
  target** — confidently returned `physis` CLI struct fields and an
  unrelated `validate` in a different crate, presented as "Key Symbols".
- physis (context verb): refused the question-as-object honestly in one
  call, then returned the exact object context in **37 ms** when given the
  id (question→object is an honest second call: `physis search`).

One task proves little — that is why the full protocol pre-registers 100
tasks, four arms (LLM / Gortex / Physis / combined), nine metrics including
**abstention** and **discovery-transfer rate**, and explicit failure
conditions. But the failure *shapes* already differ in the direction an
evidence-consuming agent cares about: would you rather your agent receive
plausible wrong symbols, or a stated refusal?

**Where they compose instead of compete.** Gortex is an excellent
*structural prior for code*; physis is the *evidence and memory layer*.
Concrete integration:

1. **Gortex indexes, Physis records.** Gortex's structural graph becomes
   observations in the log (`source: gortex`), so every derived relation
   carries the indexer's seq — a refactored symbol invalidates derived
   claims explicitly instead of silently.
2. **Context with citations.** Gortex narrows *which code matters*
   (fast, lexical/structural); Physis compiles the context packet *with
   evidence spans* and the admission boundary that refuses unmeasured
   claims.
3. **Both speak Cypher.** Gortex exports its graph to Cypher; Physis
   exports its world to Cypher 25 with per-label uniqueness constraints.
   In [Relate](https://relatedb.ai) the two graphs are queryable side by
   side: `MATCH (g:Symbol)-[:CALLS]->(p:Entity)` across the code graph and
   the evidence world.
4. **Blast radius vs blast evidence.** Gortex `prs` maps what a PR
   *touches*; Physis records what was *predicted, measured, and verified*
   about it — the receipt demo ("an AI said it was covered; the tests said
   otherwise; the log kept both").

## The four-arm benchmark

[benchmark/PROTOCOL.md](benchmark/PROTOCOL.md) pre-registers the comparison
harness: four arms (bare LLM / Gortex / Physis / combined), 100 tasks in
five categories, ten metrics with **abstention scored positively**, and
five pre-registered failure conditions. Ground truth is committed before
any engine run; the scorer (`benchmark/score.py`) never sees how a result
was produced. First measured data point in `benchmark/RUNS-arm0.md`.

**The bridge is shipped**: `tools/gortex_graphml_to_physis.py` turns a
Gortex GraphML export into evidence-log observations with the index
revision pinned on every row — staleness becomes a queryable fact.

## What this bundle deliberately does NOT include

The larger engine (private) adds: classification, coherence checking,
context compilation with admission boundaries, mechanism discovery, agent
session persistence, GUI/HUD/TUI workspaces, MCP server, export to Cypher,
and the machine/industrial adapters. Those crates exist and are being
developed in the open where licensing allows — this repo is the
dependency-free foundation they all stand on: **if you only need an honest
event log with identity, provenance, corrections and deterministic replay,
this is it.**

## Status

- 172 tests green; two runnable examples (`provenance`, `why`); publish-ready for crates.io (see PUBLISH.md — publishing needs the owner's API token), clippy-clean, Apache-2.0.
- Used in production by the author's own agents (the private engine's
  entire world model runs on these two crates).
- Star the repo if honest provenance for agents is your problem too —
  the roadmap (benchmark protocol, integration recipes, more of the
  engine open-sourcing over time) is tracked in the issues.

## Integrating with Gortex

See [INTEGRATION.md](INTEGRATION.md) — the four seams (provenance,
retrieval, query, workflow), the security matrix, and what is verified so
far. Short version: Gortex knows what the code *is*; this knows what anyone
*claimed, observed, or verified* about it. They compose; they do not
compete.

## RealityPatch v0

The change-infrastructure protocol — a versioned patch object that carries
one consequential operation end to end and proves what happened: the
spec is [`spec/realitypatch-v0.md`](spec/realitypatch-v0.md); the
reference implementation is gate-green in the engine.
