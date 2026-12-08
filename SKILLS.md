# LeagueAI skills and workflows
This is a project capability guide, not an installed Codex skill package. Tool or plugin availability must be checked in the active environment.

| Capability | Expected work | Evidence / output |
| --- | --- | --- |
| Repository research | Inspect source, history, dependencies and upstream projects | docs/RESEARCH.md with URLs and revisions |
| License review | Identify exact licenses and notice obligations before reuse | THIRD_PARTY_NOTICES.md; unresolved issues block reuse |
| Simulation engineering | Deterministic headless mechanics, resets, snapshots and actions | Regression tests and documented state contracts |
| Champion mechanics research | Verify Jax and Renekton against a single selected patch | Cited mechanics specifications and ability tests |
| Python reinforcement learning | Gymnasium integration, baselines, PPO and evaluation | Reproducible commands, seeds and checkpoints |
| Benchmarking | Measure ticks, steps, parallelism, CPU, memory and training | Raw results plus environment and scenario metadata |
| Reproducible tooling | Pin dependencies and automate setup and checks | Setup instructions, Docker/CI when justified |
| Documentation | Maintain decisions, tasks and evidence | Roadmap, task board and dated progress entries |

## Working sequence
1. Establish evidence and record unknowns.
2. Select the smallest practical experiment and define success.
3. Execute within the current assignment; capture exact commands and results.
4. Add appropriate tests for implemented behavior.
5. Update documentation with findings and next steps.

Do not infer that a capability or tool is already installed or verified because it appears here.

## Current research priorities
R08 candidate discovery is complete. The earlier R04 + R01 validation order is deferred. MS-R02 is complete as supplied, MS-R03 partial, and MS-R05 next; consult Research/MiscellaneousStuff/MS00 Research Index.md. This update authorizes documentation only. Preserve supplied preliminary findings and classify evidence as Documented, Reported, Reproduced or Proposed. Evaluate existing foundations before committing to independent implementation. Use the current roadmap and decision log rather than executing historical assignments automatically.
