# The Physis fleet — one map

The engine is one loop: **observe → world → lens → context → action**.
Every repo below is either the engine, a projection of it, or a surface
that puts it in front of a different audience.

## The engine
| Repo | What it is |
|---|---|
| [physis-engine](https://github.com/ilPez00/physis-engine) | Apache-2.0 core: 41 crates, 11 apps — observe (code, machines, feeds), append-only provenance log, admission boundary, context with receipts, abstention, MCP, export-relate. **The substance of everything else.** |

## The record (why to trust it)
| Repo | What it is |
|---|---|
| [physis-evidence](https://github.com/ilPez00/physis-evidence) | The pre-registered four-arm benchmark: ground truth before runs, mechanical scorer, negative controls — **and the published failures**. [Scoreboard](https://ilpez00.github.io/physis-evidence/). Also ships the commercial MCP binary release. |

## The world demo (the engine reading live data, on the record)
`demos/world-demo.sh` in the engine repo: ingests four public feeds
(USGS earthquakes, ECB exchange rates, CelesTrak satellites, Open-Meteo
weather) with honest receipts; answers natural-language questions from
the ingested world (quakes near California, current weather, EUR/USD);
projects the latest measured value labelled "PREDICTED, unverified";
abstains when a prop is missing; degrades honestly when a feed is down
(receipt v3 ran EXIT 0 with two of four feeds returning 503). Receipts
v1–v5 in `physis-evidence/benchmark/launch/`.

## Surfaces (each points a different audience at the engine)
| Repo | Audience | One line |
|---|---|---|
| [physis-relate-demo](https://github.com/ilPez00/physis-relate-demo) | graph DB users | Devpost entry: the world model as a provenance-carrying Relate graph |
| [physis-gate](https://github.com/ilPez00/physis-gate) | CI/DevOps | GitHub Action: gate an agent's claims file against a real world model, on every PR |
| [physis-replant](https://github.com/ilPez00/physis-replant) | anyone paying per-token | Record a verified tool recipe once; re-run the real actions forever — no inference |
| [physis-computer](https://github.com/ilPez00/physis-computer) | individual devs | A local, inspectable HTML map of your codebase — no model, no account |
| [physis-world-interface](https://github.com/ilPez00/physis-world-interface) | the Open Agentic Web | physis structural discovery over the OAW Profile 0.3 spec |
| [physis-skill](https://github.com/ilPez00/physis-skill) | assistant users | An agent skill: verify claims before making them |
| [hermes-physis](https://github.com/ilPez00/hermes-physis) | Hermes users | Semiotic grid + evidence context + verified tool replay |
| [physis-nas](https://github.com/ilPez00/physis-nas) / physis-ugreen | NAS owners | Read-only inventory + change tracking with evidence, via the Physis CLI |

## Archive / legacy
`physis-core` (superseded, redirects here) · `physis-relate` (v1 entry) ·
`physis-psychopomp`, `hermes-*`, `pika-*` (research instruments) ·
`physis-{euclid,kairos,pythagoras,nous,logos,empedocles}` (the named-machine
experiments that started the programme).
