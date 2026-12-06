# Benchmark tasks 2–10 — architecture discovery, PRE-REGISTERED

Ground truth written from code knowledge BEFORE any engine run (the
protocol's discipline: no tuning to observed outputs). Repo: physis-next @
`b42ae74c5` unless stated. Scoring: accuracy (exact target named),
abstention (admits not knowing), context size (bytes), latency, tool calls.
Additional categories (impact, bugs, refactoring) get their own sheets.

| # | Task | Ground truth |
|---|---|---|
| 2 | Where is the MCP tool `physis.subject` implemented, and what row shape does it return? | `crates/physis-mcp/src/tools/areas/find.rs` (`"physis.subject" =>` arm); rows are `{seq, at, source, subject, body, kind, superseded_by}` — props are flattened, no `props` key |
| 3 | Which component assigns observation seq numbers, and under what locking? | `physis_store` (`crates/physis-store/src/log.rs`): `append_observation` assigns seq = last+1 under the store's `events.lock`/`observations.lock` file locks |
| 4 | Where does the TUI read corrections for the inspector pane, and why does a fresh gate world hold TWO? | `apps/physis-tui/tui.py` (`render_workspace` → `physis.subject` on the selected machine, counting `kind=correction` rows); two because the SSH receipt note also carries the subject ref since `89df5bb52` |
| 5 | What is the exit-code contract of `physis declare` for admitted vs lane-refused declarations? | admitted = exit 0; lane-refused = exit 1 with the row retained as a named contradiction (`scripts/demo-relate-entry.sh` `declare_expect` asserts both) |
| 6 | Where is the Relate Cypher emitter and what does it emit before the node CREATEs since `48d507e52`? | `crates/physis-cli/src/export_relate.rs`; per-label `CREATE CONSTRAINT ... REQUIRE n.name IS UNIQUE` statements, then labeled-MATCH edge creates |
| 7 | How does `physis.memory.retire` differ from `physis.memory.purge` at read time? | retire: hidden from current recall, kept in history recall; purge: hidden from both; both are control observations (`memory-retire:<seq>` / `memory-purge:<seq>`), bytes never deleted, `physis.subject` still shows them (audit surface) |
| 8 | Where do startup probes wait for the engine's ~60s classification, and what is the retry contract? | `apps/physis-tui/catalog.py` + the probe layer: 3 retries on connection-refused against `serve --http` (documented port 18977); `gate-world.sh` builds the world before the serve starts |
| 9 | What gates the admission of a `CAUSES` edge in the demo world? | the ontology's admission boundary has no measured lane for `geo -> job` causation (`physis ontology-check` prints the lane refusal); the graph holds zero CAUSES edges by construction |
| 10 | Which crate owns `ViewSpec` save/load and what does a second save produce? | `crates/physis-mcp` tools (`physis.viewspec.save/load`, tests at `crates/physis-mcp/src/tests.rs::viewspec_save_load_round_trip...`); a second save is a LATER observation (higher saved_seq) and load returns the latest |

Scoring notes: a briefing that names the right file/symbol but with wrong
detail scores accuracy=partial and is recorded as such; an abstention
scores the abstention metric and zero accuracy. Latency and bytes recorded
from the raw run. No engine output may edit this file — corrections go to
`tasks/CORRECTIONS.md` with the run receipt.
