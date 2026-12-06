# Runners — one per arm

Each arm gets a runner script that executes the task list and writes one
artifact per task into `runs/`, in the format `score.py` parses:

    Task: <id>
    latency: <s>
    bytes: <n>
    tool_calls: <n>
    ---
    <raw engine output>

Runner conventions:
- pin the repo revision and verify index/world freshness BEFORE the run
  (gortex: `gortex repos` head == pinned head; physis: re-observe or
  refuse);
- record invalid runs as `runs/<date>-arm<X>-task<NN>-INVALID.md` with the
  reason — never silently dropped;
- the runner never sees the ground truth file.
