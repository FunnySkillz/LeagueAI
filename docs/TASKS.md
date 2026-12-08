# Task board
Preliminary research is complete; the best technical foundation remains undecided. Partial statuses below reflect the user's supplied research assessment, not locally executed validation.

## Completed setup
| ID | Status | Evidence |
| --- | --- | --- |
| SETUP-001 | DONE | Project folder, brief, README, agent/skills instructions and tracking docs exist |
| PUB-001 | DONE | GitHub main published and local/remote SHA verified |
| DOC-002 | DONE | Supplied research and plan archived and incorporated; latest foundation-selection correction applied |

## Remaining research
| ID | Task | Status | Priority |
| --- | --- | --- | --- |
| R01 | Inspect riftgym source and reusable modules | Partial | Critical |
| R02 | Compile and run LeagueSandbox RL | Open | Critical |
| R03 | Verify pylol/lolgym compatibility | Partial | High |
| R04 | Verify Brokenwings image and source availability | Open | Critical |
| R05 | Inspect datasets and trained models | Partial | Medium |
| R06 | Evaluate existing PPO implementations | Partial | Medium |
| R07 | Extract technical findings from November research | Partial | High |
| R08 | Investigate alternative public engines and forks | Open — next | Critical |
| R09 | Investigate modern champion data and mechanics sources | Partial | High |

## R08 acceptance criteria
- Search beyond MiscellaneousStuff; investigate LeagueSandbox ecosystem, Chronobreak, LoLServer and relevant Brokenwings alternatives without assuming similarly named projects are equivalent.
- Record exact URLs, revisions, availability, licenses, dependencies, patch coverage, implemented champion mechanics and evidence for headless/RL support.
- Compare reuse/integration and modernization effort; identify practical build/run experiments.
- Separate source-confirmed facts from claims and unknowns. Produce a shortlist and explicit exclusion reasons.
- Do not select an engine until the broader comparison and feasible technical validation are reviewed.

## Open questions
Is a more advanced public simulator available? Can Brokenwings run without source under applicable terms? What champion mechanics exist? Can engines integrate with riftgym with limited changes? What is the modernization effort? What throughput can our hardware achieve?

## Follow-up gates
- ARCH-001 — OPEN: joint foundation decision after research and execution evidence.
- REP-001 — OPEN: reproducible install/build with pinned versions and exact commands.
- REP-002 — OPEN: baseline agent execution with scenario, seed and logs.
- REP-003 — OPEN: tests and comparable performance measurements, including hardware/environment details.
- DATA-001 — OPEN: select one documented modern patch; 26.19 is a proposal, not a confirmed choice.
- VAULT-001 — BLOCKED: supplied plan describes 17 Obsidian notes, but no ZIP or note contents were supplied.

Earlier RES-001–005 are consolidated into R01–R09; ARCH/REP/DATA IDs remain tracked. Implementation tasks will be refined once the foundation is selected.

## Responsibilities
Online discovery: ChatGPT. Source/architecture analysis: ChatGPT and Codex. Compilation/dependency resolution and local benchmarks: Codex. Technical decisions: user and Codex jointly. Knowledge documentation: repository Markdown, with Obsidian integration when vault files are available.
