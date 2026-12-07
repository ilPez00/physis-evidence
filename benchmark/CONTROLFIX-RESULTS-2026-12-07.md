# Control-fix results — absence lane measured (2026-12-07)

Execution of `PREREG-2026-12-07-control-fix.md`, with one recorded
deviation: between pre-registration and execution, mainline gained
the **absence lane** (`first_absent_code_word` in physis-search
Auto mode: a question naming a content word absent from the code
surface returns no hits — the lane's own measurement showed the
five controls' best cosines (0.66–0.76) *exceed* real tasks', so no
score threshold separates them; vocabulary absence does). The
pre-registered kind-floor arms (A1/A2) were therefore superseded
before execution; this run measures the shipped mechanism as arm
**A3** against the pre-registered claims. No engine change was
made for this experiment (binary = main `f181e79` build, world
`armc-world4 --content`, bare `mxbai-embed-large`).

Joint rerun: tasks 2–10 (F0) + controls 101–105, one protocol
(`runs-controlfix-2026-12-07/`, 14 artifacts, 0 invalid; runner
gates context on top-hit presence only). Two instrument fixes
landed with the run and are part of the record: the runner/scorer
now treat the engine's `no match for "<q>"` line as abstention
(never as a hit id) — run-1 artifacts with a bogus `match` context
were discarded and rerun clean.

## Results

Controls (n=5): **5/5 abstained** — search returned the single
no-match line on every control (latency ~2.5 s vs ~41 s semantic;
the lane short-circuits before embedding). Scorer
`abstention=true` on all five under both credit modes; inspection
confirms engine abstention prose, no snippet-marker ambiguity.

Tasks 2–10 (n=9): body credit 7 full / 0 partial / 2 miss;
object credit 2 full / 2 partial / 5 miss. Object fulls are
tasks 3 and 7 — identical to the framing F0 object-credit set.
**Cost of the absence lane, measured:** task 6 (Relate emitter,
question containing backticked commit `48d507e52`) abstains —
the hash token is absent from code chunks. Body credit loses
exactly that one full vs the framing F0 run (7→7 body fulls net
of protocol differences; object unchanged at 2).

Derangement (rotated truth, object credit, joint tasks):
1 full — the same crate-prefix substring residual as registered
in the framing addendum (`crates/physis-mcp` ⊂ workspace.rs id).
Exact-token matching remains the registered scorer follow-up.

## Verdicts vs the pre-registered claims

- **H1 (≥3/5 controls abstain): PASS — 5/5**, exceeding the
  A1 (predicted 2/5) and A2 (predicted 3/5) kind-floor arms,
  which were not executed and are not shipped: on the measured
  distributions the vocabulary mechanism dominates threshold
  floors, which cannot separate 0.66–0.76 control cosines from
  real-task cosines.
- **H2 (tasks stay ≥3/9 full): PASS under body credit (7/9),
  FAIL under object credit (2/9)** — same split as framing.
  Headline (strict credit): **FAIL**. The absence lane itself
  costs one body-full (task 6) and no object-fulls.

Claim scope: "the absence lane converts the measured control
failures to abstentions under the C5 configuration, at the cost
of abstaining on real questions whose vocabulary the code surface
never uses (task 6)". It is not a general abstention guarantee,
and questions phrased with synonyms the code does not use will
abstain too — recorded in the lane's own contract.
