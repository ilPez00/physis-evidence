# Pre-registration — model-side rename invariance (2026-12-07)

Written and committed BEFORE any model-side run. Origin: share
6b16f5d1 turn 21 (opaque representations; "the model operates
on structure"), adopted plan §28. Engine-side invariance was
measured in `PREREG-2026-12-07-rename-invariance.md` (H1 PASS
8/9 under derivation renaming, amendment 5); this registration
covers the remaining layer: the consuming model.

## Question

Given the same retrieval packet, does the model pick the same
object when identifiers are replaced by opaque handles
(structure and evidence text preserved)?

## Conditions (tasks 2–10, F0 questions, same world/binary)

Packets are `compile --budget 800` assembled output (lexical
lanes, absence lane off) under: **A** named, **B**
`PHYSIS_OPAQUE=1`, **C** `PHYSIS_OPAQUE=derange42`. One LLM
(big-pickle via opencode, fixed model) per packet, fixed
prompt: reply with only the single packet identifier that best
answers the question. Choices mapped back through the
universe handle inverses (canonical for B, salted-true for C,
kind-shuffled salted for the control — as in
`analyze_deriv.py`).

## Claims

- **H1:** B choices agree with A on ≥7/9 tasks (mapped back).
- **Control:** shuffled-inverse C agreement ≤2/9 (sensitivity).
- **Secondary:** C-true agreement reported (salt invariance).

## Protocol / scope honesty

Packets carry evidence text (bodies, labels) unrenamed — that
is the engine's actual opaque output surface; this measures
identifier-dependence of the model's choice, not full
denotation-freedom of packets. Timeouts/invalid replies →
INVALID counted. n=9, denominators always. Model version is
whatever the endpoint serves at run time (recorded); results
bind to that serving, not to a frozen artifact.

## Amendment 8 2026-12-07 (dated, before repeat/presentation runs)

Two registered follow-ups from the first execution:

1. **A-repeat baseline (sampling floor).** The saved named (A)
   packets are re-asked twice more (same model serving, same
   prompt). A-A agreement (repeat1 vs original A, repeat2 vs
   original A) measures pure sampling variance on identical
   input. Interpretation rule fixed in advance: B-A agreement
   (4/9) is attributable to renaming only insofar as it falls
   below the A-A floor.
2. **Presentation variant B2.** Same opaque (B) packet content,
   deterministically restructured: each assembled candidate line
   `[kind] <id>: <rest>` is reformatted as an OBJECT/KIND/EVIDENCE
   block (header tokens OBJECT/KIND only; content unchanged).
   H1 bar unchanged (≥7/9 mapped agreement vs original A);
   control = kind-shuffled inverse as before. Exploratory
   question registered: does explicit structure presentation
   recover choices that raw opaque packets lose?
