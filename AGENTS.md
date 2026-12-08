# LeagueAI agent instructions
## Scope and source of truth
Read README.md, docs/PROJECT_BRIEF.md, ROADMAP.md, docs/TASKS.md, docs/PROGRESS.md and relevant decisions before working.
The original brief provides historical requirements. Read docs/DEVELOPMENT_PLAN.md and docs/DECISIONS.md for current direction. Latest user instructions supersede earlier supplied proposals. Follow the current assignment when determining scope.
Keep the simulation offline and independent of the official client and live Riot services.

## Workflow
- Current priority: document and understand the full MiscellaneousStuff ecosystem. MS-R01 inventory is complete as supplied; MS-R02 historical summary is complete as supplied; MS-R03 is partial; MS-R04 inventory is complete with runtime verification pending; MS-R05 publication analysis is complete as supplied; MS-R06 static review is complete and MS-R07 preflight is complete. Brokenwings + riftgym is the recommended reproduction target, with runtime validation pending. Read Research/MiscellaneousStuff/MS00 Research Index.md. Prior R04 + R01 bring-up and unrelated engine research are deferred. Do not begin research execution, compilation, training or implementation unless assigned.
- Use Documented, Reported, Reproduced and Proposed evidence labels. Imported research must retain its provenance; do not imply independent verification.
- Use the revised Dec 8–14 MS-R01–MS-R07 sprint; preserve R01–R09 as background tracking. Technical foundation decisions are joint user/Codex decisions after available validation.
- Record repository URLs, inspected commit IDs, access dates, licenses, dependencies and actual execution results.
- Mark unknowns and blockers explicitly. Never claim reproduction, passing tests or benchmark results without execution evidence.
- Reuse functioning components only after technical compatibility and license review; preserve applicable notices.
- Document alternatives before rewrites or major architecture choices.
- Keep changes and commits small and logically separated.
- Update docs/TASKS.md, ROADMAP.md and docs/PROGRESS.md with relevant work. Record architectural decisions in docs/ARCHITECTURE.md.
- Do not overwrite unrelated user work or commit credentials, downloaded proprietary assets, model files or generated build output inadvertently.

## Engineering
- Prefer C# and modern .NET for simulation and Python/Gymnasium for RL, unless evidence justifies another foundation.
- Use deterministic configurable seeds and simulation time independent of wall-clock time.
- Support headless, accelerated and parallel instances, structured actions, versioned state contracts, snapshots and resets.
- Keep champion mechanics separate from the core. Avoid unnecessary allocations in hot loops.
- Do not put database, web server or frontend dependencies in the simulation loop.
- Select and document one modern League patch before implementing champion mechanics. Cite mechanics sources and mark gaps rather than inventing behavior.
- Add meaningful automated regression coverage, including every champion ability. Prefer xUnit and pytest when appropriate.
- Measure performance before optimization. Record hardware, versions, seed, scenario, command and revision for benchmarks.
- Separate training and evaluation and assess simulator exploits and opponent leakage.
- Defer frontend, microservices and full gameplay expansion until the earlier phase gates are met.

## Reporting
Report what changed, what was inspected or executed, actual results, unresolved blockers and next concrete tasks.

For progress documentation, follow docs/MS_DOCUMENTATION_APPROACH.md and docs/PROGRESS_ENTRY_TEMPLATE.md. Record dated attempts, failures, evidence, reasons for direction changes and limitations. Author-stated reasons must be distinguished from inference. Site reading does not establish locally reproduced results.
