# Architecture evaluation

> MS-R06 static reuse review is complete. MS-R07 preflight is complete. Brokenwings + riftgym is the recommended reproduction target, with runtime validation pending. Backend compatibility, artifact access and local reproduction remain open. See the [MS research index](../Research/MiscellaneousStuff/MS00%20Research%20Index.md).
Status: foundation undecided. Preliminary research is complete; technical validation remains open.

The latest user direction supersedes the earlier proposal to select an independent C# engine. The supplied R08 discovery now covers 14 candidates beyond the initial scope; technically validate the shortlist before committing.

## Candidates
- Extend LeagueSandbox-RL-Learning or a suitable LeagueSandbox fork.
- Integrate riftgym with Brokenwings or another compatible available simulator.
- Reuse another public engine identified by R08.
- Build a lightweight independent C# engine if reuse proves less practical.

## Decision criteria
Compare source and binary availability, license and data rights, build reproducibility, implemented champion mechanics, supported patches, determinism, headless operation, structured state/actions, resets, parallelism, throughput on our hardware, RL integration effort and modernization cost. Separate documented capabilities, upstream reports and local results.

## Required boundaries
Offline operation without the official client or live services; headless execution; configurable seeds; simulation time independent of wall-clock time; accelerated and parallel instances; versioned observations and structured actions; snapshots and resets; champion mechanics separated from core. No database, web server or frontend in the simulation loop.

## Candidate implementation direction
If the independent engine is selected, the supplied proposal targets C#/.NET 10, xUnit and BenchmarkDotNet with Python 3.11+, Gymnasium, Stable-Baselines3, sb3-contrib MaskablePPO and PyTorch. Verify versions and compatibility before pinning them.
A persistent local host with versioned batched requests is proposed; compare local TCP and binary IPC before shared memory/native bindings. Do not copy riftgym's reported 13-action/110-feature spaces without evaluating champion requirements.
These choices are proposed, not implemented or final.

## Decision gate
Target: 2026-12-14 after R08 discovery, source comparison, dependency/license checks, builds, baseline runs and comparable benchmarks. Record blockers rather than forcing a decision solely to meet the date. Decisions are joint user/Codex decisions; see [decision log](DECISIONS.md).

MS-R03 supplied inspection identifies riftgym as an external-simulator interface and training stack, with newline-delimited JSON over TCP. Compatible backend behavior, synchronization, deterministic resets and champion-specific observation/action requirements need validation. This informs evaluation without selecting a simulator or adopting the upstream reward/schema unchanged.

MS-R04 distinguishes recorded replay playback from counterfactual simulation: Replay Gym may support imitation learning but is not an interactive combat simulator. Public riftgym and later 5v5 models have different reported observation/action/timing assumptions; compatibility must be established before reuse. Foundation selection remains open.

The original MS-R07 spike demonstrates a narrow replay contract with an explicit tick budget and canonical state hashing on the local Windows runtime. Brokenwings still serves as the working integration reference. Compare the same trace across runtimes and agree on the minimum agent interface before making a foundation decision. [Spike evidence](../experiments/FixedStepArena/README.md)
