# Gortex arm-0 ground truth — first measured comparison (2026-12-06)

Protocol source: gigaprompt chat #36 (6b1508b7, "Compare Physis Gortex") —
the four-arm benchmark (A bare LLM / B Gortex / C Physis / D combined) with
pre-registered failure conditions. This is the first **arm B vs arm C**
data point on one architecture-discovery task, recorded honestly including
the misses.

## Setup

- Host: omo. Gortex v0.64.12+824fbf792 (daemon, index **fresh** at git
  head `b42ae74c5`); Physis binary built from the same commit.
- Repo: physis-next itself (the protocol's "Physis as first subject").
- Task (architecture discovery): *"How does physis.remember validate its
  arguments and what does it return?"* — ground truth known:
  `crates/physis-mcp/src/tools/areas/memory.rs`, seq-required validation,
  structuredContent with seq/at/actor/outcome/certified/rule (+subject,
  supersedes, rivals when declared).

## Results

| | Arm B — Gortex `context --task` | Arm C — Physis `context <object>` |
|---|---|---|
| exit | 0 | 0 |
| latency | 7.31 s | 0.037 s |
| output size | 5,359 B | 979 B |
| answered the task? | **NO — wrong symbols** | abstained on the question form; correct on the object |

### Arm B detail (the miss)

`gortex context --task "How does physis.remember validate its arguments…"`
returned a confident briefing whose Key Symbols are:
- `physis` **field** in `apps/physis-overlay/src/main.rs` (the CLI struct), ×2
- `validate` **function** in `crates/physis-cognition/src/cogprim.rs`
  (CogPrimitive validation)

The target — the MCP tool handler in
`crates/physis-mcp/src/tools/areas/memory.rs` — does not appear. The
briefing is lexically plausible ("physis", "validate") but structurally
wrong for the question. **Accuracy on this task: 0; abstention: none** (it
presents the wrong symbols as "Key Symbols" with no uncertainty marker).

### Arm C detail

`physis context "How does physis.remember…"` (question as object id) →
honest refusal: "no entity named … exists in this world; check the spelling
(physis search) or re-observe", with every section rendered as "absence of
evidence, not evidence of absence". **Abstention: full.** Then
`physis context crates/physis-mcp/src/tools/areas/memory.rs` → the real
object context in 37 ms. Note the contract difference: Physis needs the
question→object step (`physis search`) first; that is a second tool call
the benchmark must count honestly.

## What this data point already says (and does not)

- Says: the two engines have different failure shapes. Gortex's failure is
  **confident wrongness** (bad for an evidence engine's consumer); Physis's
  failure mode on unresolvable queries is **named abstention** — which the
  protocol's "abstention" metric scores positively.
- Does NOT say: Gortex is worse overall (one task, one phrasing; the tool
  may perform differently with a symbol entry-point `-e`, which was not
  exercised). The 100-task protocol exists precisely to avoid this
  over-reading.

## Next slices for this lane

1. Arm B retry with `--entry-point` on the symbol (fair-play variant).
2. The question→object step as its own measured stage for arm C.
3. Tasks 2–10 of the architecture-discovery category with pre-registered
   ground truth, then the remaining four categories.
4. Arm D (Gortex index feeding Physis's context compilation) — the
   integration the competitor chats recommend.
