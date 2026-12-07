# Benchmark tasks 11–20 — architecture discovery, PRE-REGISTERED

Same protocol as tasks 2–10: ground truth written from code knowledge
BEFORE any engine run, each claim verified against the pinned tree
(physis-next @ `b42ae74c5`) by direct grep/read before this file was
written. Scoring: accuracy (exact target named), abstention (admits not
knowing), context size (bytes), latency, tool calls. No engine output may
edit this file — corrections go to `tasks/CORRECTIONS.md` with the run
receipt.

| # | Task | Ground truth |
|---|---|---|
| 11 | What happens when the store's blob archive reaches its size cap during a scan? | `crates/physis-discover/src/scan.rs` `BlobCaps { per_file_bytes, store_bytes }`: bodies over the per-file cap are recorded metadata-only (no blob); when the total `blobs/` cap is reached the scan keeps working and counts refusals in `Discovered::blobs_skipped` — refuse-not-evict, no deletion |
| 12 | How does `physis watch` decide when to re-observe, and what drives its cadence? | `apps/physis-cli/src/main.rs` `Cmd::Watch` — an interval-driven loop (the `interval` arg drives the cadence); each tick re-runs the incremental observe path, which consults the scan-state fingerprint and per-file content fingerprints so unchanged files are skipped |
| 13 | Where is the `physis.ontology.check` tool defined and handled, and is it read-only? | def: `crates/physis-mcp/src/tools.rs` (the `def("physis.ontology.check", …)` row, marked `ReadOnly` — report-only: a violation never silently drops the edge); handle: `crates/physis-mcp/src/tools/areas/ontology.rs` (`"physis.ontology.check" =>` arm, and in the read-only allow-list) |
| 14 | How does containment clearance gate search results, and where does the actor's rank enter? | `crates/physis-search/src/lib.rs`: `SearchRequest.clearance: Option<u8>`; `search()` filters fused hits by `snap.class_of(&hit.entity_id)` ≤ ceiling BEFORE ranking (a withheld hit never enters the list, so ranking can't reveal it); the actor's rank enters via `Runtime::search_kinds_at(q, limit, kinds, clearance)` — the HTTP surface passes the actor's rank |
| 15 | What bounds the notebook ask-retrieval answer, and where is the packing done? | `crates/physis-search/src/notebook.rs`: `pack_token_budgeted` does the packing; the answer synthesis is capped at 300 tokens (the `ASK_MAX_TOKENS` constant, named after physis-pro's ask cap) |
| 16 | What selection algorithm compiles an agent context packet, and what does the module promise about determinism and budget? | `crates/physis-search/src/context.rs`: MMR-with-fix selection over candidates; the module header promises the hard token budget is never exceeded (`selected_tokens <= budget`, via `physis_query::budget::count_tokens`) and that the same snapshot + query + budget yields identical selection |
| 17 | How does the engine verify a semantic embedder actually works, and what happens when the check fails? | `crates/physis-projection/src/embed.rs` `semantic_self_test`: lexically-disjoint probes the backend must answer coherently; a model that loads yet emits noise is skipped, not trusted — the cascade falls through to the labelled random-projection baseline (`semantic: false`), an honest degradation, never a failure |
| 18 | Which module stamps a session's world position, and what does an advance carry? | `crates/physis-runtime/src/session_prefix.rs` (re-exported `SessionAdvance`); `world_position(&self.snap)` derives the position from the snapshot; an advance carries what the session needs to name the world it saw (tested in `crates/physis-runtime/tests/session_prefix_loop.rs`) |
| 19 | What does the psychopomp module in the store do, and what boundary does it keep? | `crates/physis-store/src/psychopomp.rs`: imports a `psychopomp.observation/1` export into this store's log; the module header records boundaries kept "each because the alternative has already been measured as wrong somewhere in the Psychopomp programme" |
| 20 | What is physis-field and what does it run over? | `crates/physis-field/src/lib.rs`: "sparse relational cognition — a small, deterministic semantic field over a typed concept graph" |
