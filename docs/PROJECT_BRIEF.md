> Historical initial brief. Current direction is in [Development Plan](DEVELOPMENT_PLAN.md), [Roadmap](../ROADMAP.md) and [Decisions](DECISIONS.md). Preliminary research is complete; simulator selection remains open. The original immediate assignment below is superseded by the current research sprint.

# LeagueAI — Independent League of Legends AI Research Platform

## 1. Project objective

Build an independent, high-performance League of Legends simulation and reinforcement learning platform.

The long-term objective is to train AI agents capable of learning champion combat, trading, farming, positioning, itemization, decision-making and eventually full 5v5 gameplay.

The project must operate in an independent offline simulation environment without requiring the official Riot Games client.

## 2. Existing research

Analyze the following public repositories:

- [https://github.com/MiscellaneousStuff](https://github.com/MiscellaneousStuff)
- [https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning)
- [https://github.com/MiscellaneousStuff/riftgym](https://github.com/MiscellaneousStuff/riftgym)
- [https://github.com/MiscellaneousStuff/pylol](https://github.com/MiscellaneousStuff/pylol)
- [https://github.com/MiscellaneousStuff/lolgym](https://github.com/MiscellaneousStuff/lolgym)
- [https://github.com/MiscellaneousStuff/tlol](https://github.com/MiscellaneousStuff/tlol)
- [https://github.com/MiscellaneousStuff/tlol-py](https://github.com/MiscellaneousStuff/tlol-py)
- [https://github.com/MiscellaneousStuff/LoLRLE](https://github.com/MiscellaneousStuff/LoLRLE)
- [https://github.com/MiscellaneousStuff/riftgym/issues](https://github.com/MiscellaneousStuff/riftgym/issues)
- [https://github.com/MiscellaneousStuff/brokenwings](https://github.com/MiscellaneousStuff/brokenwings)

Investigate additional relevant repositories and upstream dependencies.

Do not assume that every repository is accessible, maintained, compatible or reusable.

For each repository, determine:

- Purpose and functionality.
- License and redistribution requirements.
- Latest development activity.
- Programming language and dependencies.
- Supported League of Legends version.
- Architecture and code quality.
- Compatibility with other repositories.
- Working features and limitations.
- Components we can reuse.
- Components that should be rewritten.
- Availability of trained models and datasets.

Preserve all applicable copyright and license notices.

## 3. Preferred technology stack

- C# and modern .NET for the simulation engine.
- ASP.NET Core for future APIs and orchestration.
- Python for reinforcement learning.
- Gymnasium for AI environment integration.
- Stable-Baselines3 and PyTorch for initial AI training.
- Angular and Angular Material for future visualization.
- PostgreSQL and EF Core where persistent storage is necessary.
- Docker for reproducible environments.
- GitHub Actions for continuous integration.
- xUnit and pytest for automated testing.

These preferences are not absolute. If the existing implementation provides a significantly better technical foundation, document the alternatives before introducing unnecessary rewrites.

## 4. Architecture requirements

The simulation engine must:

- Be independent of the official League client.
- Support headless execution.
- Support deterministic simulation with configurable seeds.
- Separate simulation time from real-world time.
- Support accelerated simulation.
- Support parallel simulation instances.
- Expose game state through a versioned interface.
- Accept structured champion actions.
- Support game-state snapshots and resets.
- Avoid unnecessary allocations in performance-critical loops.
- Separate champion-specific mechanics from the core engine.
- Support automated regression testing.

Do not introduce a database, web server or frontend dependency into the simulation loop.

## 5. Initial project structure

```
LeagueAI/
    src/
        LeagueAI.Simulation/
        LeagueAI.Champions/
        LeagueAI.Contracts/
        LeagueAI.Benchmarks/
    tests/
        LeagueAI.Simulation.Tests/
        LeagueAI.Champions.Tests/
        LeagueAI.Integration.Tests/
    python/
        leagueai/
        tests/
        training/
    third_party/
    benchmarks/
    docs/
    docker/
    scripts/
    .github/workflows/
    README.md
    ROADMAP.md
    AGENTS.md
    THIRD_PARTY_NOTICES.md
```

Adapt this structure where justified by the repository analysis.

## 6. Development phases

### Phase 0 — Research and feasibility

Analyze all relevant public repositories.

Determine whether we should:

A. Extend LeagueSandbox-RL-Learning.

B. Integrate with riftgym and an available compatible simulator.

C. Build a lightweight C# simulation engine using reusable concepts and appropriately licensed components.

Compare these approaches based on implementation effort, performance, maintainability, licensing and long-term scalability.

Document results in docs/RESEARCH.md and docs/ARCHITECTURE.md.

### Phase 1 — Reproduce existing results

- Establish a working local simulation environment.
- Run an existing scripted or trained agent if available.
- Execute a reproducible 1v1 combat scenario.
- Measure simulation throughput.
- Measure CPU and memory consumption.
- Document installation and execution instructions.
- Identify dependency and compatibility problems.

Do not claim successful reproduction unless it has actually been executed and verified.

### Phase 2 — Combat simulation

Implement or reuse the following mechanics:

- Champion attributes.
- Movement and positioning.
- Collision detection.
- Health and mana.
- Physical, magic and true damage.
- Armor and magic resistance.
- Attack speed.
- Attack windup.
- Auto-attacks.
- Spell casting.
- Cooldowns.
- Projectiles.
- Buffs and debuffs.
- Crowd control.
- Death and respawn.
- Deterministic game-state resets.

### Phase 3 — Champion implementations

Initially target:

- Jax.
- Renekton.

Use one explicitly selected and documented modern League patch.

Implement champion-specific abilities, passive mechanics, resource systems and ability interactions.

Write regression tests for every ability.

Do not invent undocumented mechanics or silently mix data from different patches.

### Phase 4 — Reinforcement learning integration

Expose the simulation through a Python Gymnasium-compatible environment.

Implement:

- Observation space.
- Action space.
- Action masks.
- Episode termination.
- Configurable reward functions.
- Seeded resets.
- Random agents.
- Scripted baseline agents.
- PPO training.
- Model checkpoints.
- Evaluation against baseline agents.

### Phase 5 — Self-play

Implement:

- Agent versus agent combat.
- Historical opponent checkpoints.
- Opponent diversification.
- Randomized starting conditions.
- Training and evaluation separation.
- Win-rate tracking.
- Elo-based evaluation.

Ensure that evaluation cannot be misleadingly inflated through training against identical opponents or exploitable simulator bugs.

### Phase 6 — Performance

Benchmark:

- Simulation ticks per second.
- Agent steps per second.
- Concurrent simulation instances.
- CPU utilization.
- Memory utilization.
- Training throughput.

Optimize measured bottlenecks before introducing additional architectural complexity.

### Phase 7 — Gameplay expansion

Gradually implement:

- Minion waves.
- Last-hitting.
- Experience and gold.
- Champion leveling.
- Items and item effects.
- Runes.
- Turrets.
- Recall and purchasing.
- Wave management.
- Vision.
- Jungle.
- Team objectives.
- Multi-agent gameplay.

### Phase 8 — Visualization

Only after a working simulation and training pipeline exists, develop an Angular frontend supporting:

- Simulation playback.
- Champion matchup configuration.
- Training session management.
- Live metrics.
- Model comparison.
- Combat event timelines.
- Champion movement visualization.
- Checkpoint management.

## 7. Engineering rules

- Prefer working software over speculative architecture.
- Reuse existing code only when legally and technically appropriate.
- Do not rewrite functioning components without justification.
- Maintain automated tests.
- Keep commits small and logically separated.
- Document technical decisions.
- Never fabricate benchmark results.
- Avoid premature microservices.
- Avoid premature frontend development.
- Keep the simulation independent of live Riot services.
- Record blockers explicitly.
- Maintain ROADMAP.md with completed and outstanding tasks.
- Maintain AGENTS.md with repository-specific development instructions.

## 8. Immediate assignment

Execute Phase 0 now.

Inspect the available repositories, licenses, source code, documentation and dependencies.

Create:

1. docs/RESEARCH.md
2. docs/ARCHITECTURE.md
3. ROADMAP.md
4. AGENTS.md
5. README.md
6. THIRD_PARTY_NOTICES.md

Select the most practical technical foundation based on evidence.

Then attempt Phase 1 using that foundation if dependencies and licensing permit.

Run all feasible tests and benchmarks.

At completion, report:

- What was investigated.
- What was successfully executed.
- What code can be reused.
- What remains unavailable.
- The recommended architecture.
- Actual test and benchmark results.
- The next concrete implementation tasks.

Do not implement the frontend or attempt the complete project in the initial execution. Establish a verified technical foundation first.
