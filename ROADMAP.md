# LeagueAI roadmap
Start: 2026-12-08. Target MVP: 2027-03-01. Approximately 12 weeks at an estimated 8–12 hours/week; dates are planning assumptions.

## Completed
- [x] Create project folder and documentation structure.
- [x] Add README, AGENTS.md, SKILLS.md, task board and progress log.
- [x] Create Git repository and publish documentation to GitHub.
- [x] Incorporate supplied preliminary research and development plan.

Preliminary research and supplied R08 candidate discovery are complete. Simulator foundation selection, dependency verification and local reproduction are not complete.

## Milestones
| Milestone | Target | Deliverable | Status |
| --- | --- | --- | --- |
| M0 — Research | 2026-12-14 | Verified dependencies and evidence-backed architecture decision | In progress; R08 discovery complete, R04 + R01 next |
| M1 — Reproduction | 2026-12-28 | Existing simulation and baseline agent running | Pending |
| M2 — Integration | 2027-01-11 | Our own controllable simulation environment | Pending |
| M3 — Champions | 2027-01-25 | Jax and Renekton with tested combat mechanics on a pinned patch | Pending |
| M4 — AI training | 2027-02-08 | First independently trained agent | Pending |
| M5 — Self-play | 2027-02-22 | Agent competition and separated evaluation | Pending |
| M6 — MVP | 2027-03-01 | Reproducible research results and documentation | Pending |

## Research sprint
| Date | Assignment | Expected result |
| --- | --- | --- |
| 2026-12-08 | R08 alternative engine research | Completed supplied discovery: 14 candidates and five-project shortlist; validation pending |
| 2026-12-09 | Source and architecture comparison | Unsuitable engines eliminated with reasons |
| 2026-12-10 | Dependencies and licenses | Reusable components identified |
| 2026-12-11 | Installation and compilation | Working simulator candidates |
| 2026-12-12 | Existing AI agents | Verified baseline |
| 2026-12-13 | Performance benchmarks | Comparable throughput |
| 2026-12-14 | Joint architecture decision | Development-ready foundation |

Dates do not imply completion or scheduled automation. If candidates cannot run, record blockers and reconsider the plan jointly.

## Later development
Full combat mechanics, champion regression tests, Gymnasium integration, MaskablePPO, checkpointing, self-play and performance optimization follow foundation selection. Broader gameplay (minions, economy, items, runes, objectives, multi-agent/5v5) and visualization are later research, outside the initial MVP requirement.
See [tasks](docs/TASKS.md), [architecture](docs/ARCHITECTURE.md) and [development plan](docs/DEVELOPMENT_PLAN.md).
