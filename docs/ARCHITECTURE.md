# Architecture and decisions
Status: requirements captured; foundation selection pending Phase 0.

## Required boundaries
The simulation must run offline and headless without the official client or live services. Use deterministic configurable seeds and simulation time independent of real time. Support accelerated execution, parallel instances, structured actions, versioned game state, snapshots and resets. Separate champion mechanics from core simulation.

Keep databases, web servers and frontends outside the simulation loop. Avoid unnecessary allocations in performance-critical code.

## Preferred stack, not yet validated
C# / modern .NET simulation; Python, Gymnasium, Stable-Baselines3 and PyTorch training; xUnit and pytest tests. Docker and GitHub Actions for reproducibility. ASP.NET Core, Angular/Material and PostgreSQL/EF Core are future options only where needed.

## ADR-001 — Foundation selection
Status: pending.
Options:
- A: extend LeagueSandbox-RL-Learning.
- B: integrate riftgym with an available compatible simulator.
- C: build a lightweight C# simulator using appropriately licensed components and reusable concepts.

Decision requires repository/license evidence, compatibility findings and a practical Phase 1 reproduction plan. Do not equate preferred stack with a completed technical decision.

## Deferred decisions
- Target modern League patch and sources.
- Runtime versions and dependency pins.
- Simulation tick model, state/action schema and Python bridge.
- Snapshot format and determinism validation.
- Observation/action spaces, rewards and evaluation design.
- Persistence, orchestration and visualization.

## Planned layout
Follow the brief's src/, tests/, python/, third_party/, benchmarks/, docs/, docker/, scripts/ and .github/workflows/ layout when implementation begins. Adapt only with documented justification.

## Decision record template
Date; status; context; evidence; options; decision; consequences; validation; follow-up task IDs.
