# We verify one claim about your repo — free, with a receipt you can re-check yourself

*2026-12-10. Draft for dev.to / longform. Every number in here links to a
shipped, sealed artifact. Nothing is promised that is not already
fulfilled.*

## The offer

Give me a **public repository and one sentence** like these:

- "This module is dead — nobody calls it."
- "This service is still used."
- "A depends on B."

I verify it with Physis — a
deterministic evidence engine, offline, no model that "believes" things
for you — and send you a **receipt**: the verdict, the evidence
sequence behind it, and a sealed wallet your team re-verifies alone,
offline, for months. One free claim per person. The form is here:
**[free-receipt.sandboxes.club](https://free-receipt.sandboxes.club)**.

## The receipts already exist — all three are public

We did not start with promises. We fulfilled three claims first, on
public repos, and published the tool's own output:

1. **[A Python receipt](https://ilpez00.github.io/physis-engine/receipt-sample.html)** —
   psf/requests: *"requests.get() ends up calling Session.request."*
   Observed offline (121 files → 3,060 entities), gated: two hops
   VERIFIED with cited evidence sequences, one hop honestly
   NO_EVIDENCE where the fold of the day could not resolve the
   instance-method call.

2. **[A Rust receipt](https://ilpez00.github.io/physis-engine/receipt-sample-rust.html)** —
   clap 4.6.10: *"Command::get_matches ends up running the parser's
   get_matches_with."* The first decomposition named a hop that does
   not exist — and the gate said **NO_EVIDENCE** instead of stretching
   the claim to fit. The wrong decomposition is archived beside the
   corrected one (5/5 VERIFIED, every hop cited). A wrong claim gets an
   honest receipt, not a guess.

3. **[Customer zero](https://ilpez00.github.io/physis-engine/receipt-customer-zero.html)** —
   our own question about our own code (a private repo — the receipt's
verdicts rest on the observed world, and the wallet verifies offline
regardless of repo access): *"The physis-argumentation
   crate is dead — nothing in the workspace calls it."* The machinery
   VERIFIED; the CLI entry point cites no edge into the crate — and the
   gate refuses to say "dead". It says NO_EVIDENCE, twice, because
   absence is not refutation.

## The part we think is the product: a receipt survives the engine

After the Python receipt shipped, we fixed the gap it exposed
(receiver resolution — merged as PR #670 on the private source).
Then we re-verified **the same sealed wallet** with the upgraded
engine: **verdicts held** (drift 0 — the two VERIFIED lines still
hold, and the transitive hop is honestly still NO_EVIDENCE: it is not
a direct call), with **receipts moved 2** reported rather than hidden.

Both sample wallets re-verify against a fresh observe of the same
repos with the shipping engine: clap **5/5, drift 0, receipts moved
0**; requests verdicts held, **drift 0**. Sealed means re-checkable,
not a screenshot.

## What a receipt is not

It is not a report that says "looks fine". Every line cites the
observation behind it (`#190604`-style sequences); re-run the gate and
you get the same bytes; the wallet records drift when the code moves
underneath it. When the tool says *no evidence*, that is what it says
— it does not invent a finding.

## If you want the full map

One free claim is the product in miniature, not a teaser. If it lands,
the [Reality Audit](https://reality-audit.sandboxes.club) is the full
version: dependencies, inconsistencies, stranded commitments, priced
options, one executed verified change.

---

*The receipts above were produced by `physis gate`, `physis report`
and `physis wallet seal` — deterministic, offline, no account. The
engine source is not public yet; the receipts and their sealed wallets
are the public surface, and every wallet re-verifies offline from the
archive.*
