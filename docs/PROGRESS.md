# Progress log
Append dated entries with scope, evidence, decisions, checks, blockers and next tasks.

## 2026-12-08 — Documentation initialization
- Inspected D:\MyDocuments and identified Arbeit as the existing development-project directory.
- Adopted LeagueAI as the project name from the supplied brief, within Project_AI_SuperBot_LeagueOfLegends.
- Preserved the original brief and established README, AGENTS, SKILLS, ROADMAP, task board, research/architecture placeholders and third-party notice tracking.
- Scope: documentation setup only. No repositories analyzed, dependencies installed, implementation written, training run or performance measurements made.
- Decision: defer foundation selection until Phase 0 evidence is available.
- Next: RES-001 and RES-002.

## Entry template
- Date and task IDs:
- Work completed:
- Sources / revisions:
- Commands and observed results:
- Decisions:
- Blockers / unknowns:
- Next tasks:


## 2026-12-08 — GitHub publication preparation
- Selected leagueai as the repository name to match the project brief.
- Expanded README with objectives, status, first milestone, design goals, preferred stack and documentation links.
- Added ignore rules for local settings, build output and training artifacts.
- Published documentation to https://github.com/FunnySkillz/LeagueAI on main. Initial commit: 83e6258. Git confirmed the new remote branch and upstream tracking.

## 2026-12-08 — Research and plan reconciliation
- Incorporated both supplied attachments, preserved their original text under docs/sources, and summarized findings with provenance.
- Recorded preliminary research as complete; source/build/runtime validation remains open.
- Applied the latest correction: simulator foundation is undecided. The earlier option C selection is superseded by broader engine comparison; R08 is next.
- Updated roadmap, task priorities, sprint dates, evidence labels, responsibilities, README, agent/skills instructions and license tracking. Added development plan and decision log.
- Recorded the target MVP as 2027-03-01 and effort as an unvalidated 8–12 hours/week assumption.
- No Obsidian ZIP or note contents were supplied; vault installation remains blocked.
- No simulator code, dependency installation, benchmark or local upstream reproduction was performed in this documentation update.

## 2026-12-08 — R08 supplied candidate discovery incorporated
- Preserved the original R08 attachment and added a 14-candidate register, five-project shortlist, blockers and reproduction order.
- Marked R08 discovery complete while retaining technical validation as outstanding; updated R02/R04 status to reflect supplied findings without claiming successful execution.
- Set R04 + R01 Brokenwings/riftgym source, protocol, image and module investigation as next; recorded a two-development-day bring-up cap and fallback.
- Updated current documentation and contributor instructions. Simulator foundation remains open.
- Recorded the claimed 31-note Obsidian vault as unavailable because no archive or note contents were supplied.
- Scope: documentation import and reconciliation only; no independent upstream verification, builds, tests, agent runs or benchmarks.

## 2026-12-08 — MiscellaneousStuff ecosystem plan and documentation approach
- Preserved the supplied ecosystem attachment, recorded all 19 repository leads and five conceptual generations, and created the eight requested Obsidian-compatible research notes.
- Recorded MS-R01 complete as supplied, MS-R02 next, and MS-R03–MS-R07 pending. Captured each-generation timeline deliverables, reported dataset leads, revised dates and responsibility boundary.
- Superseded prior immediate engine-validation ordering; no compilation, training, implementation or full chronology investigation performed.
- Checked https://miscellaneousstuff.github.io/, indexed selected research articles, and reviewed documentation practices in the 2023 dataset article and 2026 5v5 article. Added linked source guide and reusable progress-entry template.
- Evidence scope: website structure and selected publication content checked; research claims are not locally reproduced. Full MS-R02 and MS-R05 remain pending. RSS link retrieval failed; no feed or automation was configured.

## 2026-12-08 — MS-R02 and MS-R03 vault imports
- Preserved both original attachments under docs/sources and replaced the timeline/dependency placeholders with attributed research summaries.
- Added MS03A Module Reuse Matrix, source-file links, reported dependencies/protocol/rewards, potential defects and outstanding validation tasks.
- Updated current status: MS-R01 complete, MS-R02 complete at supplied historical-summary level, MS-R03 partial, MS-R04 next, MS-R05–MS-R07 pending.
- Retained exact-commit chronology, runtime compatibility, source/image availability and artifact reuse rights as unresolved. The supplied researcher's lack of Docker/.NET does not establish this computer's capabilities.
- No simulator run, independent benchmark, new code import or complete source audit performed. Claimed 34/36-note vault archives were not supplied; repository notes were updated directly.

## 2026-12-08 — MS-R04 dataset/model inventory imported
- Preserved supplied MS-R04 attachment and updated the vault inventory with DS01–DS08 and MD01–MD05.
- Added MS04A Maknee Replay Dataset and MS04B Experiment Queue (E01–E06).
- Recorded reported 700,000+ Maknee matches, sample-size lead, Jinx conversion details and differing public/5v5 interfaces with verification caveats.
- Marked MS-R04 inventory complete, runtime verification pending; MS-R05 next and MS-R03 still partial.
- No data, model or binary downloaded or executed. Claimed 39-note vault archive was not supplied; repository notes were updated directly.

## 2026-12-08 — MS-R05 publication analysis imported
- Preserved the supplied MS-R05 attachment and added the publication analysis, training blueprint, failure modes and reproduction gates.
- Recorded the reference-to-Numba-to-Rust progression, differential testing method, reported 5v5 model/training settings, simulator defects and imitation-learning warning.
- Marked MS-R05 complete at the supplied analysis level; MS-R06 reusable components is next.
- No source, model weights, browser artifact or benchmark was locally reproduced. Reported GH200 throughput, internal Elo and win rates remain external claims.

## 2026-12-08 — MS-R06 static reuse review

- Pinned five public repositories and inspected riftgym metadata, file paths and imports for the snapshot pool, vector wrapper, protocol and trainer.
- Recorded reuse candidates, adaptation costs, a 1v1 reproduction candidate and conditions for switching to a fallback.
- MS-R07 is next. Image access, model weights and runtime results remain unverified.

## 2026-12-08 — MS-R07 baseline preflight

- Resolved the public Brokenwings OCI index and platform digests. Inspected amd64 image provenance labels and the pinned riftgym tree and release listing.
- Recommended a single headless upstream duel as the first reproduction target. The Windows host lacks a verified container runtime and Python interpreter. Image execution and compatible checkpoint availability remain open.
- See the [preflight evidence and execution criteria](../Research/MiscellaneousStuff/MS07%20Architecture%20Decision.md).

## 2026-12-09 — Checkpoint-free 1v1 smoke test prepared

- Reviewed the pinned upstream launcher, environment and checkpoint test. Added a bounded two-episode harness that reports observation and action dimensions, outcomes and trace hashes.
- Recorded digest-pinned launch commands in the [MS-R07 runbook](../Research/MiscellaneousStuff/MS07%20Architecture%20Decision.md).
- Execution remains pending on a Linux amd64 Docker host with Python 3.11+.

## 2026-12-09 — First headless Brokenwings run

- GitHub Actions pulled the pinned image and completed both episodes. All interface checks passed.
- Identical seed and actions yielded termination at 20 steps versus truncation at 80. Next compare reset observations and the first diverging step on reused and fresh servers.
- [Run and reproduction notes](../Research/MiscellaneousStuff/MS07%20Architecture%20Decision.md#github-actions-result-on-2026-12-09).

## 2026-12-09 — Brokenwings reset divergence isolated

- Both reused-server and fresh-container trials diverged at reset in the opponent's two position fields. All four episodes completed.
- Next control uses a claimed, idle opponent to test whether the built-in opponent moves before the initial observation.
- [Diagnostic evidence and next control](../Research/MiscellaneousStuff/MS07%20Architecture%20Decision.md#repeatability-diagnostic-on-2026-12-09).

## 2026-12-09 — Idle control and four-case repeatability matrix

- The claimed-idle control matched at reset and diverged during steps.
- All four matrix jobs completed, with valid observations and action masks, increasing game ticks, and no launcher container leaks. All idle pairs first diverged at step 1. The built-in opponent case still diverged at reset.
- Published the instrumented harness on main. The next experiment isolates one fixed absolute move and its observation timing.
- [Matrix outcomes and rerun commands](../Research/MiscellaneousStuff/MS07%20Architecture%20Decision.md#repeatability-matrix).

## 2026-12-09 — Fixed-command experiment planned

- Reviewed the pinned transport, reset and step paths and compared them with the Gymnasium API and the upstream fixed-step research. The public image's labeled source revision returned HTTP 404 anonymously.
- Added the [ten-task experiment plan](MS_R07_EXPERIMENT_PLAN.md), with no-command and fixed-command controls, reused and fresh server batches, and decision criteria for exact replay. Execution remains queued.

## Fixed-command experiment completed

- All three stationary controls and all twenty fixed moves passed. Reused and fresh servers returned variable sample times and positions for identical move payloads.
- Fixed-time interpolation reduced the observed position spread estimate. The available client path still exposes no verified command application boundary.
- Recommend retaining Brokenwings as the integration reference and testing a small original fixed-step environment for exact replay. [Results and rerun commands](MS_R07_EXPERIMENT_PLAN.md#execution-results)

## 2026-12-10 — Original fixed-step replay spike verified

- Added a dependency-free C# prototype with seeded spawns, integer movement and collisions, explicit step budgets and versioned state hashes. The local .NET SDK 9.0.318 compiled Release with zero warnings and errors.
- Ten replays after reset and ten replays in fresh processes matched their baseline. A changed command first diverged at tick 2. Collision, bounds, termination and multi-tick checks passed.
- Next verify the trace across platforms and specify an agent-facing contract. [Prototype and verification command](../experiments/FixedStepArena/README.md)

## 2026-12-10 — Cross-platform replay verified

- Ubuntu 24.04 x64 and Windows Server 2022 x64 passed the verifier using .NET SDK 9.0.318. Both full traces matched across platforms, including all 18 emitted hashes. Changing the command first changed the state at tick 2 on both platforms. [GitHub Actions evidence](https://github.com/FunnySkillz/LeagueAI/actions/runs/48626089965)
- Drafted reset, observation, action, step, reward and episode end behavior with acceptance checks. Next implement and verify the [v0 agent adapter](../experiments/FixedStepArena/AGENT_CONTRACT.md).
