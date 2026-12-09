# RealityPatch v0 — specification

Status: **implemented**. The reference implementation is the `physis-patch`
crate in the [engine](https://github.com/ilPez00/physis-engine) (gates:
`crates/physis-patch/tests/gates.rs`, all five green), exposed on the CLI
(`physis patch apply|show`) and over MCP (`physis.patch.apply|show`).
A worked example — a supplier-discontinuation casefile — ships in the same
tree under `demos/manufacturing/`.

Version: v0 · 2026-12-09 · Apache-2.0, like the engine. Comments and
adapter submissions welcome through the evidence repo's issues.

---

## 1. The problem this solves

When an AI agent (or a script, or a person) changes something consequential,
the change usually has no object. It is a diff in a chat log, an API call in
a dashboard, a line in a ticket. When it goes wrong — and EY's December 2026
survey of 1,754 agent-running organizations reports a failure or near miss
at **99%** of them in the prior year — the questions that matter have no
answer: *what exactly did it intend, what state did it believe, what was it
authorized to change, what actually happened, and what can be repaired?*

A RealityPatch is the object that answers those questions, because it is
the only thing that was passed around.

## 2. The object

A RealityPatch is a versioned, serializable, inspectable JSON document.

```json
{
  "id": "patch:9f2c1a4b7d3e5f60",
  "base_seq": 0,
  "scope": ["app.conf"],
  "before": [
    { "target": "app.conf", "sha256": "3a26c9a0…7950c6" }
  ],
  "plan": [
    {
      "kind": "write",
      "target": "app.conf",
      "content": "timeout=120\n",
      "reversible": true,
      "idempotent": true
    }
  ],
  "verification": [
    { "check": "file_hash", "target": "app.conf", "sha256": "8ac56ba2…0335a2" }
  ],
  "receipt": null
}
```

Field contract:

| Field | Meaning | Rule |
|---|---|---|
| `id` | stable identity, derived from the plan's content | two patches with the same intended effect share an id |
| `base_seq` | the world revision the plan was computed against | v0 file domain: 0; the before-pins carry the state contract |
| `scope` | exactly which entities the patch claims | the patch may not touch anything outside it |
| `before` | expected `(target, sha256)` per pinned item | **every plan op must have a pin**; a pin that no longer matches refuses the op BY NAME |
| `plan` | ordered ops: `kind`, `target`, payload, `reversible`, `idempotent` | declared per op; the flags are honesty declarations, checked at the gate |
| `verification` | postconditions (`file_hash`, `absent` in v0) | the verdict comes from these checks, never from the apply status |
| `receipt` | written by the engine after execution | per-op status, compensation reality, verdict text |

Stages: `draft → planned → applied_complete | applied_partial | refused →
verified | not-verified`. Every stage transition appends an **append-only
stage row** (`{patch_id, stage, at, note}`), so the decision record is
reproducible from the artifact plus its stage log alone — no access to the
original session required.

## 3. The five invariants (the gates)

These are enforced, not conventions. Each one is a test in the reference
implementation, run against a real filesystem fixture:

1. **Slice**: `plan → apply → verify` completes end to end; a second
   `verify` re-derives the same verdict from the artifact alone.
2. **Stale plan**: if the world moves between `plan` and `apply`, the op is
   refused *by name* — the refusal names the expected and observed
   digests — and the world is untouched.
3. **Partial failure**: ops that applied and ops that did not are accounted
   for individually; the stage is `applied_partial`; nothing is silently
   retried.
4. **Honest compensation**: an op declared `reversible: false` records
   `compensation: none — this side effect cannot be undone` in its
   receipt row. No verb in the system ever claims an undo it cannot
   perform.
5. **Replay**: a third party holding only the artifact and the stage log
   reconstructs the complete decision record.

## 4. What a conforming engine must never do

- Never claim cross-system ACID. Multi-source execution is saga-shaped:
  prepare, apply, re-observe, verify, compensate where the target truly
  supports it; record partial completion by name.
- Never grant authority through the patch. Authorization is a separate
  axis; v0 leaves it to the executing surface (the reference CLI records
  the actor, and the act engine's receipts carry who ran what).
- Never rewrite history. Refusals, partial completions and failed checks
  are records, not deletions.
- Never call an applied-but-unverified patch a success. The verdict text
  distinguishes `verified` from `applied_complete` in plain words.

## 5. The wire: how agents submit

The same artifact, three surfaces, one gate set:

```sh
# a person, from a shell
physis patch apply patch.json          # exit 0 only if verified

# an agent, over MCP
physis.patch.apply  { "patch": { …the artifact… } }
physis.patch.show   { "id": "9f2c1a4b7d3e5f60" }
```

The MCP tool returns the receipt with the stage and verdict in the
response — an agent's claim that it completed a task is not a verification
result; the engine's is.

## 6. A worked example

The manufacturing casefile (`demos/manufacturing/` in the engine repo):
a supplier discontinues a component. The fixture world seeds 28
observations, nine BOM edges are declared through a real admission
boundary, the impact walk names every assembly that requires the
discontinued part, and three substitution plans are priced from the rows —
including the one where the "cheaper" replacement is more expensive once
its adapter is counted. Receipt v2, run log included.

## 7. Adapting it to your domain

v0's op kinds are file-domain (`write`, `delete`). The object shape is
domain-neutral: a new domain adds op kinds and verification check kinds —
it does not change the artifact, the stages, or the gates. The reference
`physis-act` substrate generalizes the same way (typed ops with declared
reversibility, expected-state guards, receipts).

Write an adapter in this order:

1. Define your op kinds with **honest** `reversible` flags — `false` is a
   feature, not an admission of weakness.
2. Define your verification checks as mechanical predicates over your
   world's own state.
3. Keep the refusal paths: stale pins, unsupported ops, unverifiable
   checks must be records, not errors swallowed.
4. Then — and only then — add authority levels. v0 has none by design;
   earned autonomy is a separate, measured ladder.

## 8. Status and limits (stated in the same breath as the claims)

- Implemented and gate-green on the **file domain**. Other domains are
  future work with the same gates.
- Verification checks are mechanical (hashes, existence). Semantic checks
  ("the config is valid") need a domain checker and are not claimed.
- No distributed-transaction semantics; partial completion and compensation
  are the honest substitutes.
- No authority ladder in v0; the engine records the actor, the ladder is a
  separate pre-registered packet.
