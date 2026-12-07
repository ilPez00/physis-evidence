# physis-gate — GitHub Marketplace listing draft (2026-12-07)

The action is marketplace-ready (action.yml with branding present).
Publishing needs one release tagged with a semver tag on the repo — the
operator does it from the Releases page ("Draft a new release" → tag
v1 → publish), then the listing appears under Marketplace via the
action.yml metadata.

## Listing name
Physis Gate — verify agent claims against a real world model

## Description (short)
Gate an agent's claims file against a pinned, checksum-verified Physis
world before it reaches your README, your docs or your customers. Two
modes: `claims` (verify a claims file) and `impact` (zero-config
change-impact report on every PR).

## Long description (paste)
Agents assert. Physis verifies. This Action runs the pinned public
Physis Computer binary (checksum-verified at the tag — the pin is the
point), loads your repository's world model, and checks a claims file's
statements against observed evidence: each claim comes back VERIFIED,
REFUSED or STALE — with the observation seqs behind the verdict. In
`impact` mode it emits a zero-config change-impact report on every pull
request: what the changed files touch in the observed world.

The gate never edits your claims; a failed claim is a record, not a
silence. Works on public repos out of the box; the world model is built
from the repo itself.

## After publishing the release, verify
- The action appears at github.com/ilPez00/physis-gate (the "Use this
  GitHub Action" path) — Marketplace listing follows the release tag.
- Smoke: examples/ has the smoke workflows (smoke.sh, smoke-impact.sh).
