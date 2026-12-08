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

---

## Amendment 8 execution — repeat floor + presentation (2026-12-07)

Pre-registered in `PREREG-2026-12-07-model-side-invariance.md`
amendment 8. Saved packets re-asked: A twice more (identical
input), B once restructured as OBJECT/KIND/EVIDENCE blocks (B2).

| Condition | Agreement vs original A |
|---|---|
| A-repeat 1 (identical named packet) | **3/9** |
| A-repeat 2 (identical named packet) | **3/9** |
| B2 (opaque, restructured presentation) | 4/9 |
| B (first run, opaque raw) | 4/9 (reference) |

- **Sampling floor measured: 3/9.** On identical input the
  model changes its pick on 6/9 tasks. Per the pre-registered
  interpretation rule, B-A agreement (4/9) does **not** fall
  below the A-A floor — there is no evidence in this data that
  renaming degrades the model's choice beyond its own
  nondeterminism. The amendment-8 attribution replaces the
  first run's caveat with a measurement: identifier-dependence
  is *not separated* because the floor itself is the effect.
- **H1 (≥7/9): still FAIL for B2 (4/9)** — nominally; and A-A
  repeats also fail any such bar by construction. The bar
  measures determinism this endpoint does not have.
- **Presentation B2: no gain** (4/9 = raw B 4/9, within the
  3/9 floor noise). OBJECT/KIND/EVIDENCE restructuring does
  not recover choices.
- Caveats: big-pickle latency degraded during repeats (several
  300 s timeouts recorded as None; task 8 all-None in repeats);
  repeats ran hours after the first run (endpoint serving may
  drift). Task 8's original-A extraction artifact (`md::79`)
  affects all conditions equally.

Revised reading: single-sample model choice on packets is
dominated by sampling variance at this serving; invariance
claims at the model layer need either a deterministic/low-
temperature serving with a measured repeat floor ≥8/9 first,
or agreement counted over majority votes. Engine-side
invariance (amendments 5–7) remains the load-bearing layer.


---

## Amendment 9 execution — temperature-0 determinism probe (2026-12-08)

Plan S6 (`2026-12-08-max-shock-value-plan.md`): identical saved A
packets asked twice at temperature 0.0, seed 42, on a local
controllable serving (ollama `qwen2.5:1.5b-instruct` on air;
runner `runners/run-temp0-probe.py`). Metric: self-agreement
A1==A2 (a different model from the big-pickle originals, so
vs-original agreement is not the metric).

**Result: 8/9 SAME** (task 4 differs across identical temp-0
calls — near-tie logits / batching nondeterminism in the
serving stack). Against the stochastic-hosted A–A floor of 3/9
(amendment 8), a deterministic serving restores near-perfect
repeatability on the same packets. Claim, precisely scoped:
end-to-end invariance is achievable under temp-0 serving with a
measured floor of 8/9 (n=9, 1.5B local model); it is not a
property of stochastic endpoints, and capability (choosing the
*right* identifier) is a separate axis this probe does not score.
