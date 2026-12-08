# The benchmark that caught our engine lying

*Every number in this post comes from a pre-registered benchmark record
(`github.com/ilPez00/physis-evidence`, `benchmark/`). Ground truth was
committed before any engine ran. The scorer is mechanical. The failures
are published because deleting them would have been easier.*

## The confidence we had to earn

Ask a coding agent "where is X implemented in this repository?" and you
get a file path, stated confidently. Ask a hosted memory API what the
user prefers and you get a fact, stated confidently. Confidence is free
in this industry; correctness is billed separately.

A 2026 benchmark (VibeMemBench) ran twelve pairings of memory systems
with coding agents and found that **eleven of twelve failed to beat the
same agent with memory switched off**. Read that again: the memory
industry's own evaluation literature says that, most of the time, the
product is a net negative. And every one of those systems answered with
the same calm certainty whether it was helping or hurting.

We build Physis — an evidence engine. It observes a world (a codebase,
machines, feeds), records every fact as an append-only observation with
provenance, and folds the log into a typed world model. Agents query it
over MCP. We decided that before we showed it to anyone, we would
measure whether it actually beats the alternatives — with a protocol
rigid enough that we couldn't wiggle out of a bad result.

## Rule zero

The protocol has one rule that does all the work: **the ground truth is
written before any engine run.** A task sheet with the answers is
committed first — ten architecture-discovery questions about the
engine's own repository, each with its file, its symbol, its behavioral
truth. Engine outputs may never edit the sheet; corrections live in a
separate corrections log, and a correction may only *add* locating
paths, never remove one. A scorer reads the run artifacts and the task
sheet and decides every cell mechanically. No human grades the outputs;
no human can nudge a verdict.

Then we ran four arms on the same tasks: an LLM agent loop in clean
sessions, a structural code graph, the Physis pipeline, and the two
combined.

## The scoreboard

| Arm | Full | Partial | Miss | Abstain | Speed |
|---|---|---|---|---|---|
| LLM agent loop | 2/2 | — | — | — | ~5–9 min, dozens of calls |
| Structural code graph | 1 | 2 | **5** | 0 | ~0.7 s, 1 call |
| **Physis pipeline** | **4** | 3 | 2 | **0** | **~43 s, 2 calls** |
| Combined | 1 | 0 | **7** | — | ~0.8 s |

The fast arms are 100× cheaper and 10× faster than the agent loop — and
mostly wrong. The structural graph's misses are one failure shape:
lexically plausible, semantically wrong, never abstaining. It finds
files whose *names* match the question and answers from them, forever
confident. The combined arm is the saddest row in the table: bolting the
evidence engine onto the structural mapper inherited the mapper's wrong
files, and Physis then faithfully described the wrong object. Integration
without an admission boundary at the seam just launders the upstream
error.

Our pipeline — after the fixes this post describes — answers 4 of 9
fully and 3 more partially, at 43 seconds and two tool calls. The agent
loop matches accuracy at 5–9 minutes. That gap is the product thesis.

## The part we nearly didn't publish

Alongside the real tasks we registered five **negative controls**:
questions about subsystems that do not exist in the repository — leader
election, OAuth2 verification, a gRPC transport, snowflake-ID sequence
sharding, a Kafka consumer. We proved each absence with grep *before any
run*. The only correct behaviour is abstention.

**The first run: 1 of 5.**

Our pipeline confidently pointed at an attention-architecture document
for leader election, at the MCP surface docs for gRPC, at a world-model
source file for snowflake sharding, at a platform-plan document for
Kafka. A second operator ran the same controls independently the same
day and got the same result. The failure replicated before we could have
coordinated a story about it.

Here is the diagnosis, and it is the reason we're writing this: **the
embedding model scores absent subsystems *higher* (0.66–0.76) than the
real ones.** The retirement documentation for the project contains the
word "retired"; a question about retiring memories retrieves it over the
code that implements retirement. No score threshold separates confident
wrongness from absence, because the wrongness out-scores the truth.

## What fixed it — and what the fix costs

The separating signal turned out to be vocabulary. Measured over
27,484 code-derived text chunks in the world: all eighteen registered
real-task questions had **zero** plain-word tokens absent from the code
surface; all five controls had at least one (grpc, kafka, snowflake,
oauth2, elect/leadership/lease). The fix is an absence lane: before any
retrieval runs, the question's plain-word tokens are checked against the
code surface's word set, and one absent token abstains the whole
pipeline — *"nothing in this world's evidence names these terms; treat
the answer as UNKNOWN."*

We got the tolerance wrong twice before it was right. The first version
of the morphological tolerance let the code's word `electric` claim the
question's `elect`, and `leases` claim `lease` — control 101 re-opened,
caught only because we re-ran the controls after every change. The final
tolerance is one-directional (the question's token may extend a code
word; a code word may not extend the question's token), pinned by tests
on the exact measured pairs.

And the cost is real, so we state it: **a real question phrased with a
synonym the code never uses will abstain too.** "Which part hands out
sequence numbers" passes. "Who doles out the identifiers" would not.
Implementation discovery that refuses to guess about what it cannot see
is a contract, and contracts have premiums.

## The receipts themselves

After the fixes, the re-run held the scoreboard and flipped the arc's
origin question to a full answer with the right file — the memory
retire/purge implementation, which the first version of the search had
abstained on entirely.

And the receipts are not metadata garnish. `physis export-relate` turns
the world into a Cypher 25 script where every node carries
`evidence_seqs` — the observation numbers that established it. Measured
this week: **272,014 observations → an 86 MB script → 71,673 nodes
loaded into Relate in 78 seconds.** The graph an agent queries is the
graph an auditor can walk backwards through: fact → observations →
sources → timestamps.

## Why we published the failures

The market this engine is entering now claims provenance everywhere —
Zep made it a headline talk, SurrealDB ships "answers you can prove," a
2026 micro-ecosystem of claim-verification tools formed in months. We
read all of them while writing this. The field converged on *recording*
provenance. It has not converged on *verifying* it: none of the
neighbors runs negative controls on itself, none publishes a
pre-registered evaluation, none abstains as a measured behaviour rather
than a compliance checkbox.

A provenance claim without a measurement protocol is a marketing
sentence. The protocol is cheap to build — rule zero plus a mechanical
scorer is a weekend — and it is the only asset in this space that gets
stronger every time it catches you. Ours caught us four times this week:
an abstention artifact masquerading as absence, a confidence floor
reading the wrong scale, an embedder confidently wrong about absence,
and a tolerance that re-opened a closed control. We fixed all four
because they were published where we could see them.

The engine is Apache-2.0. The benchmark record — task sheets, scorer,
scored CSVs, corrections log, the controls with their absence proofs —
is public. Grade us with it. Or fork it and grade someone else; that
was always the point.

*Links: scoreboard — https://ilpez00.github.io/physis-evidence/ ·
record — github.com/ilPez00/physis-evidence · engine —
github.com/ilPez00/physis-engine*
