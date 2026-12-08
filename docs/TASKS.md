# Task board

> Current direction (2026-12-08): MS-R01 supplied inventory of 19 repositories is complete. MS-R02 historical summary is complete as supplied, MS-R03 source analysis is partial, and MS-R04 inventory is complete with runtime verification pending; MS-R05 is next; MS-R06–MS-R07 remain pending. Research execution and implementation are not authorized by this documentation update. The previous R04 + R01 / alternative-engine execution order is deferred. See the [MS research index](../Research/MiscellaneousStuff/MS00%20Research%20Index.md).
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
| R01 | Inspect riftgym source and reusable modules | Partial — deferred behind MS research | Critical |
| R02 | Compile and run LeagueSandbox RL | Partial research; compilation/run open | Critical |
| R03 | Verify pylol/lolgym compatibility | Partial | High |
| R04 | Verify Brokenwings image and source availability | Source forks discovered; validation deferred behind MS research | Critical |
| R05 | Inspect datasets and trained models | Partial | Medium |
| R06 | Evaluate existing PPO implementations | Partial | Medium |
| R07 | Extract technical findings from November research | Partial | High |
| R08 | Investigate alternative public engines and forks | Discovery complete; technical validation outstanding | Critical |
| R09 | Investigate modern champion data and mechanics sources | Partial | High |

## R08 validation criteria after completed discovery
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
- VAULT-001 — BLOCKED: latest supplied plan describes 31 Obsidian notes (previously 17), but no ZIP or note contents were supplied.

Earlier RES-001–005 are consolidated into R01–R09; ARCH/REP/DATA IDs remain tracked. Implementation tasks will be refined once the foundation is selected.

## Responsibilities
Online discovery: ChatGPT. Source/architecture analysis: ChatGPT and Codex. Compilation/dependency resolution and local benchmarks: Codex. Technical decisions: user and Codex jointly. Knowledge documentation: repository Markdown, with Obsidian integration when vault files are available.

## Deferred execution tasks: R04 + R01
Use [R08 shortlist](R08_ALTERNATIVE_ENGINES.md). Pin riftgym and candidate source revisions; trace transport, state/actions, reset/step flow and version assumptions; verify image availability/terms and exact digest; compare public forks with the required RL bridge; identify compatible checkpoints and reusable engine-independent modules. Record exact source paths and license notices before reuse.
Attempt feasible reproduction with logs. Limit Brokenwings bring-up to two development days, then use LeagueSandbox RL + pylol as fallback if needed. No candidate build, test, agent run or benchmark is complete yet.

## Current MS assignments
MS-R01 complete (supplied inventory); MS-R02 complete (supplied historical summary); MS-R03 partial (riftgym source inspection); MS-R04 inventory complete (runtime verification pending); MS-R05 complete at supplied publication-analysis level; MS-R06 next; MS-R07 pending.
For MS-R02, establish each generation's evidenced start/stop, problem, implementation, training results, technical problems, reasons for transitions and still-relevant components. Do not infer failure from inactivity. Full requirements and note templates are in the [research index](../Research/MiscellaneousStuff/MS00%20Research%20Index.md).
The original eight requested Obsidian-compatible notes plus MS03A Module Reuse Matrix now exist in Research/MiscellaneousStuff/. This does not constitute receipt or installation of the previously claimed 31-note vault.

MS-R04 supplied inventory includes DS01–DS08, MD01–MD05 and proposed E01–E06 experiments. Downloads, licenses, schema/patch compatibility and execution remain unverified. MS-R05 publication analysis is complete as supplied; MS-R06 reusable components is next. Experiment listing is not execution authorization.
