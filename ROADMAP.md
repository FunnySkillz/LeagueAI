# LeagueAI roadmap

> Current direction (2026-12-08): MS-R01 supplied inventory of 19 repositories is complete. MS-R02 historical summary is complete as supplied, MS-R03 source analysis is partial, MS-R04 inventory is complete with runtime verification pending, MS-R05 publication analysis is complete as supplied, and MS-R06 is next; MS-R07 remains pending. Research execution and implementation are not authorized by this documentation update. The previous R04 + R01 / alternative-engine execution order is deferred. See the [MS research index](Research/MiscellaneousStuff/MS00%20Research%20Index.md).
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
| M0 — Research | 2026-12-14 | Verified dependencies and evidence-backed architecture decision | In progress; R08 discovery complete, MS-R05 next |
| M1 — Reproduction | 2026-12-28 | Existing simulation and baseline agent running | Pending |
| M2 — Integration | 2027-01-11 | Our own controllable simulation environment | Pending |
| M3 — Champions | 2027-01-25 | Jax and Renekton with tested combat mechanics on a pinned patch | Pending |
| M4 — AI training | 2027-02-08 | First independently trained agent | Pending |
| M5 — Self-play | 2027-02-22 | Agent competition and separated evaluation | Pending |
| M6 — MVP | 2027-03-01 | Reproducible research results and documentation | Pending |

## Current MiscellaneousStuff research sprint
| Assignment | Target dates (2026) | Status |
| --- | --- | --- |
| MS-R01 — 19-repository inventory | Dec 8 | Complete as supplied |
| MS-R02 — Chronological history | Dec 8–9 | Complete as supplied; exact commit dates open |
| MS-R03 — Source and dependencies | Dec 9–10 | Partial |
| MS-R04 — Datasets and models | Dec 10–11 | Inventory complete; runtime verification pending |
| MS-R05 — Publications | Dec 11–12 | Next |
| MS-R06 — Reusable components | Dec 12–13 | Pending |
| MS-R07 — Foundation / reproducible baseline | Dec 14 | Pending |

Dates are planning targets. The user intends to complete MS-R02–MS-R06 in discussion first. No scheduled execution, compilation, simulator development or frontend work is initiated. Original R08 discovery remains complete; alternative-engine and Brokenwings bring-up execution is deferred.

## Later development
Full combat mechanics, champion regression tests, Gymnasium integration, MaskablePPO, checkpointing, self-play and performance optimization follow foundation selection. Broader gameplay (minions, economy, items, runes, objectives, multi-agent/5v5) and visualization are later research, outside the initial MVP requirement.
See [tasks](docs/TASKS.md), [architecture](docs/ARCHITECTURE.md) and [development plan](docs/DEVELOPMENT_PLAN.md).
