# Arm D results — semantic mapper + gortex-fed compile (2026-12-07)

First arm-D scoring under the current protocol (the 2026-12-06 arm
D inherited the old mapper's misses at 1/0/7).

## Construction (provenance seam, INTEGRATION.md §1)

- `gortex export ~/ff-bench/main-src5 --format graphml --kinds
  function,file --repo main-src5` (index fresh at pinned
  `b42ae74c5aac…`; 120 MB GraphML).
- Bridge `tools/gortex_graphml_to_physis.py` →
  239,271 observations (source `gortex`, `index_rev` pinned),
  appended after the armc-world4 log (seqs 272014–511284) into
  `armc-world5`.
- Per task: mapper = semantic search top-1 (joint-run artifacts,
  C5 configuration, reused verbatim); context = `physis compile
  --focus <mapper top>` on world5 with the F0 question.

Artifacts: `runs-armd-2026-12-07/` (9 runs; task 6 mapper
abstained via absence lane → search-only artifact).

## Results

| Credit | Full | Partial | Miss |
|---|---|---|---|
| body | 7 | 0 | 2 |
| object | 2 | 2 | 5 |

Object fulls: tasks 3, 7 — identical to arm C (joint/F0 object
credit fulls). Body fulls identical to the joint C run (7/9).

## Reading

- **Failure condition 1 (D not worse than best standalone):
  holds** under both credits (D = C object 2/9, D = C body 7/9
  within this run's protocol; cross-protocol comparisons to the
  lane's C5 recording carry the limit-20 caveat).
- The gortex-fed world did not change any acted-on object:
  outcome is mapper-bound. What gortex changed is packet
  richness (structural neighbourhood around the focus object is
  now gortex-derived and revision-pinned), not top-1 selection.
  Where the semantic mapper is wrong (tasks 2, 4, 5, 8, 9, 10
  at object level), arm D faithfully compiles the wrong object —
  the original inheritance failure, now with a better mapper
  whose errors are framing-sensitive (framing results).
- Task 6: mapper abstains (absence lane) → D abstains with it.
  The integration seam does not rescue mapper absence, by
  construction here; a gortex-structure-first mapper (arm B
  style) remains the untested alternative arm-D variant.

Claim scope: "arm D as constructed (semantic mapper + gortex-fed
compile) matches arm C under both credit modes on tasks 2–10;
the integration's measurable delta today is provenance-pinned
structural context, not accuracy."
