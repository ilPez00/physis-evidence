# dev.to / blog long-form outline — "We benchmarked our own memory engine and published the failures"

Working title options:
- "The benchmark that caught our engine lying"
- "Memory with receipts: how an evidence engine learned to say I don't know"

Structure (~1800 words, every number from the pre-registered record):

1. **Cold open** — the Wallaby quote: a hosted memory pipeline silently
   drops a fact and the answer looks as confident as a correct one. Then
   the reveal: we measured OUR engine doing the moral equivalent —
   answering four questions about subsystems that do not exist.
2. **The protocol** — rule zero: ground truth before any engine run.
   Task sheets, mechanical scorer, four arms. Why pre-registration is
   the only defense against tuning-to-the-benchmark.
3. **The scoreboard** — agent loop 2/2 (slow), structural graph 1 full
   and never abstaining, Physis 4 full / 0 abstain at 43 s, the combined
   arm inheriting the structural arm's misses. Include the table.
4. **The failure** — five negative controls, absence-proven by grep.
   First run: 1/5. The pipeline answered "where does leader election
   live" with an attention-architecture doc. Replicated by a second
   operator the same day.
5. **The diagnosis** — the embedder scores absent subsystems HIGHER
   (0.66–0.76) than real ones. No threshold separates them. This is the
   part most teams would not publish.
6. **The fix** — vocabulary against the code surface. The measurement
   that justified it (18 real tasks: zero absent tokens; 5 controls: ≥1).
   The bug inside the fix (prefix family claimed `elect` from
   `electric`), caught by re-running the controls, fixed by making the
   family one-directional. Re-verified: 5/5 controls, scoreboard
   unmoved.
7. **What it costs** — synonym-phrased questions abstain. The contract:
   implementation discovery refuses to guess about what it cannot see.
8. **The receipts themselves** — provenance chains on every fact, the
   272k→71,673-node export in 78 s, as-of reads where temporality is
   data.
9. **Close** — the scoreboard is the moat, not the code. Pre-registration
   is cheap. Publishing failures is cheaper than being caught by them.

Every claim links its artifact: benchmark/PROTOCOL.md, the scored CSVs,
the controls sheets, scoreboard.html.
