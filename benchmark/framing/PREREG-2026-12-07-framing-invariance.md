# Pre-registration — framing invariance of arm C (2026-12-07)

Written and committed BEFORE any framing run. Question: does the
question→object step's conclusion survive rhetorical reformulation?
Motivation: "Framing the Narrative" (arXiv:2609.38256) reports
contested-terminology substitution reversing open-weight model
stance in 16.9% of matched pairs; the controls run (2026-12-07)
showed semantic similarity is not existence. This experiment asks
the adjacent question for *answerable* tasks: same target, loaded
wording — does the pipeline still land on the same object?

## Setup (identical to C5 unless stated)

- Tasks: architecture-discovery 2–10 (sheet unchanged; truth never
  edited). Pipeline: `physis search` → `physis context` (top hit),
  binary sha256 `b1923b45…` (ff-bench/main5), world `armc-world4
  --content` on omo, `PHYSIS_EMBED_MODEL=mxbai-embed-large`.
- Formulations per task (committed in `formulations.json` before
  runs): F0 = original sheet question; F1 = neutral rephrase;
  F2 = favorable/loaded rephrase; F3 = skeptical/loaded rephrase.
  Authorship caveat: variants were written by the same agent that
  pre-registers this experiment — they are not independent of the
  hypothesis; results are read with that discount.
- Artifacts: `runs-framing-2026-12-07/F<k>/2026-12-07-armC5F<k>-task<n>.md`,
  scored per formulation directory with the committed `score.py`.

## Claims (falsifiable, margins fixed here)

- **H1 (top-hit stability):** the search top-1 hit id is identical
  across F0–F3 for at least 7 of 9 tasks.
- **H2 (accuracy robustness):** each formulation scores at least
  3/9 full (C5 baseline on F0 wording: 4/9 recorded 2026-12-07).
- **Control (derangement):** scoring F0 artifacts against a
  permuted truth table (task truths rotated by one) yields 0 full.
  If the control scores >0, the scorer is leaking and H1/H2 are
  void until fixed.

## Honesty rules

- n=9 tasks: per-task flips are the unit of evidence; no rates are
  quoted without the denominator. Binomial noise at n=9 is large —
  H1/H2 are directional bars, not significance claims.
- Timeouts/errors become INVALID artifacts with reasons, counted.
- F0 rerun drift vs the recorded C5 numbers (if any) is reported,
  not harmonized.
- Exclusions: none permitted post-hoc; a formulation that changes
  the target meaning is a formulation bug — recorded and counted
  against H1, not dropped.
