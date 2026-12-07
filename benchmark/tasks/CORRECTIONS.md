# Task-sheet corrections

The pre-registered sheet's own convention: corrections live here, never
in the sheet. A correction may only ADD locating paths to a ground-truth
cell — never remove one, never change the behavioural claim. Each entry
carries the date and the source of the added fact, and the source must
predate any engine run it could affect (no tuning to observed outputs).

| # | Correction | Ground truth (paths added) |
|---|---|---|
| 7 | 2026-12-07: the cell describes behaviour only and names no file, so no run can score full on it. The implementation home was known before the benchmark existed — `docs/MCP_SURFACE.md` (2026-12-06: "five tools added (viewspec save/load, memory retire/purge, model artifact)") and the M1 demo receipts name the MCP memory tools' file. Added so a run that reaches the file can be credited; the behavioural half of the truth (retire keeps history recall, purge hides both, bytes never deleted) is unchanged. | `crates/physis-mcp/src/tools/areas/memory.rs` |
