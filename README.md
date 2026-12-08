# LeagueAI

**An independent, offline simulation and reinforcement learning research platform for League of Legends.**

LeagueAI aims to provide a reproducible environment for learning champion combat, trading, positioning and decision-making, with a long-term path toward full 5v5 gameplay. The simulation will run headlessly without the official Riot client or live Riot services.

> **Status: planning and documentation.** Phase 0 research is next. There is no runnable simulator or training pipeline yet, and no test or benchmark results have been verified.

## First milestone

Establish a verified technical foundation for reproducible 1v1 combat:

1. Investigate existing simulators, RL integrations, licenses and dependencies.
2. Compare extending LeagueSandbox-RL-Learning, integrating riftgym with a compatible simulator, and building a lightweight C# engine.
3. Select a foundation using documented evidence.
4. Reproduce an available agent scenario and measure throughput, CPU and memory use.

Initial champion targets are **Jax** and **Renekton**, using one explicitly selected and documented modern League patch.

## Design goals

- Deterministic simulation with configurable seeds, snapshots and resets.
- Simulation time independent of wall-clock time, with accelerated and parallel execution.
- Versioned state contracts and structured champion actions.
- Champion mechanics separated from the simulation core.
- Gymnasium-compatible environments, baseline agents, PPO training and eventually self-play.
- Regression-tested mechanics and reproducible evaluation and benchmarks.

## Preferred technology

| Area | Preferred stack |
| --- | --- |
| Simulation | C# and modern .NET |
| Reinforcement learning | Python, Gymnasium, Stable-Baselines3, PyTorch |
| Automated tests | xUnit and pytest |
| Reproducibility | Docker and GitHub Actions |
| Later orchestration / visualization | ASP.NET Core, Angular and Angular Material |
| Persistence, if needed | PostgreSQL and EF Core |

These are preferences, pending research. Databases, web servers and frontends will remain outside the simulation loop. Visualization follows a working simulation and training pipeline.

## Start here

Read the [project brief](docs/PROJECT_BRIEF.md), [roadmap](ROADMAP.md) and [task board](docs/TASKS.md). The next work is repository and license research; installation and execution instructions will be added after a foundation is actually reproduced.

| Document | Purpose |
| --- | --- |
| [Project brief](docs/PROJECT_BRIEF.md) | Full original requirements |
| [Roadmap](ROADMAP.md) | Phases and completion gates |
| [Tasks](docs/TASKS.md) | Actionable work and acceptance criteria |
| [Progress](docs/PROGRESS.md) | Dated evidence and blockers |
| [Research](docs/RESEARCH.md) | Repository findings and compatibility |
| [Architecture](docs/ARCHITECTURE.md) | Alternatives and technical decisions |
| [Agent instructions](AGENTS.md) | Contributor and coding-agent rules |
| [Skills](SKILLS.md) | Project capabilities and workflows |
| [Third-party notices](THIRD_PARTY_NOTICES.md) | Reuse and licensing records |

## Contributing

Follow [AGENTS.md](AGENTS.md). Keep changes focused, record evidence, update tasks and progress, and distinguish planned behavior from verified results. Preserve applicable third-party notices and justify rewrites. Never invent mechanics, test results or performance numbers.

## Licensing and affiliation

A project license has not yet been selected. Third-party components must be reviewed before reuse; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

LeagueAI is an independent research project and is not affiliated with or endorsed by Riot Games. League of Legends is a trademark of Riot Games.
