# Model-side rename invariance — results (2026-12-07)

Execution of `PREREG-2026-12-07-model-side-invariance.md`.
Packets: `compile --budget 800` assembled text (lexical lanes,
absence lane off) on armc-world4; one fixed LLM
(big-pickle via opencode) per packet, fixed prompt, tasks 2–10.

## Results

| Task | A (named) choice | B opaque | C salt-true | Control (shuffled map) |
|---|---|---|---|---|
| 2 | document:docs/LOCAL_MODEL_STACK.md::16 | DIFF | DIFF | DIFF |
| 3 | symbol:…bitemporal.rs::tx_seq_is_… | DIFF | DIFF | DIFF |
| 4 | document:…tui-workspace-globe-demo.md::13 | SAME | SAME | DIFF |
| 5 | document:scripts/demo-relate-entry.sh::110 | SAME | SAME | DIFF |
| 6 | document:…m1-demo-script.md::19 | SAME | SAME | DIFF |
| 7 | file:crates/physis-mcp/src/tools/areas/memory.rs | DIFF | SAME | DIFF |
| 8 | `md::79` (extraction artifact, see below) | DIFF | DIFF | DIFF |
| 9 | document:…cross-domain-causal-demo-receipt.md::82 | SAME | SAME | DIFF |
| 10 | symbol:apps/physis-gui/src/world.rs::pin_with_baseline_… | DIFF | DIFF | DIFF |

**Agreement: B 4/9 · C-true 5/9 · control 0/9.**

## Verdicts

- **H1 (≥7/9): FAIL — 4/9.** The model does not reliably pick
  the same object when packet identifiers become handles.
- **Control: sensitive (0/9 ≤ 2)** — the measurement can
  distinguish; this is not an insensitive-instrument artifact
  of the run-3 kind.
- **Attribution caveat (registered follow-up):** no
  same-packet repeat control was run, so identifier-dependence
  is not separated from LLM sampling variance. A-repeat
  agreement is the missing baseline; until measured, the
  honest claim is "choice changes under renaming at this
  rate", not "renaming causes the change" per task.
- Task 8's A-side extraction (`md::79`) is a reply-parse
  artifact counted as DIFF for all conditions; excluding it
  would give B 4/8 — still below bar.

## Scope

One serving of one model, lexical packets, evidence text
(bodies/labels) intact in all conditions (registered scope).
Engine-side acted-on-object invariance (amendment 5) does not
transfer to the model layer: the packet is invariant, the
consumer is not — the next lever is packet presentation for
models (inspect-shaped structure, handle+evidence grouping),
which is a design question, not a retrieval one.
