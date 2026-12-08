# Task board
Statuses: TODO, IN PROGRESS, BLOCKED, DONE. DONE requires evidence. IDs remain stable.

| ID | Status | Task | Acceptance / evidence |
| --- | --- | --- | --- |
| SETUP-001 | DONE | Establish documentation | Brief, instructions, skills, roadmap, research/architecture placeholders and tracking files exist |
| RES-001 | TODO | Inspect all brief repositories and issues | Purpose, availability, revision/activity, language, dependencies, League version and sources recorded per repository |
| RES-002 | TODO | Audit licenses and upstream dependencies | License files and reuse/redistribution obligations recorded; missing licenses flagged |
| RES-003 | TODO | Evaluate implementation quality and compatibility | Working/claimed features distinguished; architecture, limitations, integration constraints, reusable/rewrite candidates recorded |
| RES-004 | TODO | Locate models and datasets | Availability, provenance, usage terms and compatible versions documented |
| RES-005 | TODO | Compare foundation options A/B/C | Evidence-backed comparison of effort, performance evidence, maintainability, licensing and scalability |
| ARCH-001 | TODO | Select foundation and reproduction experiment | Decision, rationale, constraints and fallback documented after RES-001–005 |
| REP-001 | TODO | Establish reproducible local environment | Pinned versions and installation commands with actual results |
| REP-002 | TODO | Run 1v1 with available agent | Scenario, seed, command, revision and execution evidence |
| REP-003 | TODO | Run feasible tests and baseline benchmarks | Actual test counts/results and throughput, CPU, memory measurements with methodology |
| DATA-001 | TODO | Select target modern patch | Explicit patch and trustworthy mechanics/data sources before champion implementation |

## Blockers and unknowns
No execution blocker has been verified yet. Repository availability, licensing, dependencies, runtime availability and compatible simulator versions remain unassessed.

## Next action
Start RES-001 and RES-002; do not treat the documentation scaffold as completed research.


## Repository publication
- PUB-001 — DONE: published README and project documentation to FunnySkillz/LeagueAI; git push confirmed main and upstream tracking.
