# X/Twitter thread draft — post as-is or trim (2026-12-07)

1/ Your agent's memory can't show its work. When a hosted memory API
silently drops a fact, the wrong answer looks exactly as confident as
the right one. I built an engine where every fact cites its evidence —
and it refuses to answer when it can't know. 🧵

2/ The demo: ask "how does memory retire differ from memory purge at
read time?" Physis finds the file, and the answer carries the receipt:
which observations established it, when, seq numbers attached.

3/ The part nobody ships: the refusal. Ask about a subsystem that
doesn't exist and Physis answers:
"nothing in this world's evidence names these terms; treat the answer
as UNKNOWN."
Not a confident guess. A record.

4/ We measured this. Five questions about subsystems that don't exist
(absence-proven before any run): first version answered 4 of 5
confidently — wrong. Fixed. Now 5/5 abstain, verified twice.

5/ And the positive side: pre-registered tasks, mechanical scorer,
ground truth written before any run. The pipeline: 4 full / 3 partial
answers at ~43s and 2 tool calls. The agent loop: same accuracy at
5–9 minutes and dozens of calls.

6/ Scale: 272,014 observations → 86 MB Cypher → 71,673-node Relate
graph in 78 seconds. Every fact in the graph carries evidence_seqs.

7/ Apache-2.0, local-first, one binary. The MCP context server is a
9.6 MB download — no crates, no build:
curl -L github.com/ilPez00/physis-evidence/releases/download/v1.10.0-mcp/physis-context-mcp-1.10.0-linux-x86_64.tar.gz | tar xz
Repo: github.com/ilPez00/physis-engine · Benchmark record (with the failures): github.com/ilPez00/physis-evidence
