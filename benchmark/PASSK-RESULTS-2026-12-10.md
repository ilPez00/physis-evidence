# Pass^k campaign results — k=3 servings (2026-12-10)

Execution of the V-3 follow-up defined in physis-next
`research/passk-prep-2026-12-10/README.md` (headline decision:
object credit primary, body diagnostic).

## Protocol (as executed)

- Binary: physis @ `f181e79e2072b08d3cb4ec0189c52e4d6a1b54e7`
  (the control-fix measurement binary — historical fidelity: the
  mechanism under measurement is the absence lane as shipped then,
  not today's engine).
- World: `armc-world4 --content` (272,256 observations), embedder
  ollama `mxbai-embed-large` (same as #568).
- Runner: `runners/run-joint.py` (identical protocol to #568:
  tasks 2–10 F0 + controls 101–105, context gated on top-hit
  presence), three servings k=1..3 back-to-back
  (`runs-passk-k{1,2,3}-2026-12-10/`).
- Scorer: `score.py`, both credit modes, task sheet +
  `architecture-discovery-controls-2026-12-07.md` for controls.

One protocol deviation, recorded: the first driver launch wrapped
the outdir in an unexpanded `$k` and clobbered a single directory;
it was killed, discarded, and rerun clean. The artifacts scored
here are from the clean rerun only.

## Results

| Credit | k=1 | k=2 | k=3 | pass^3 (all-k full) | any-of-3 |
|---|---:|---:|---:|---:|---:|
| body | 7/9 | 7/9 | 7/9 | **7/9** (2,3,4,5,7,8,10) | 7/9 |
| object (headline) | 2/9 | 2/9 | 2/9 | **2/9** (3,7) | 2/9 |

Per serving: body partial 0, abstain 3 (tasks 6, 8, 9 — `top=empty`
in every serving); object partial 2, abstain 3. Latency ≈335 s,
bytes 46,561, tool calls 17 per serving (identical bytes across
k — deterministic retrieval on a frozen world; only latency jitters).
Controls: **5/5 abstain in all 3 servings, both credits**
(3.8 s, 598 bytes, 5 calls each).

## Reading

- The campaign layer is deterministic where the model layer was
  not: identical bytes/verdicts across k. pass^3 == pass^1 here
  for both credits — repetition adds no variance because there is
  no sampling at this layer (search→context is deterministic;
  the 3/9 A–A floor from amendment 8 belongs to the LLM choice
  layer, a different serving).
- Headline (object): **pass^3 = 2/9 (tasks 3, 7)**. Body
  diagnostic: pass^3 7/9. The 5-task gap is unchanged from the
  k=1 record: right path in packet, wrong acted-on object.
- Nothing was tuned to these numbers; thresholds were not lowered
  after seeing results (there was nothing to lower — the run is
  the measurement).

Artifacts: `scored-passk-k{1,2,3}-{body,object}.csv`,
`scored-passk-k{1,2,3}-controls-{body,object}.csv`,
`runs-passk-k{1,2,3}-2026-12-10/`.
