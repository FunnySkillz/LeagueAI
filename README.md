# LeagueAI

> Current direction (2026-12-08): MS-R01 supplied inventory of 19 repositories is complete. MS-R02 historical summary is complete as supplied, MS-R03 source analysis is partial, MS-R04 inventory is complete with runtime verification pending, MS-R05 publication analysis is complete as supplied, and MS-R06 is next; MS-R07 remains pending. Research execution and implementation are not authorized by this documentation update. The previous R04 + R01 / alternative-engine execution order is deferred. See the [MS research index](Research/MiscellaneousStuff/MS00%20Research%20Index.md).

**An independent, offline simulation and reinforcement learning research platform for League of Legends.**

LeagueAI aims to provide a reproducible environment for learning champion combat, trading, positioning and decision-making, with a long-term path toward full 5v5 gameplay. The simulation will run headlessly without the official Riot client or live Riot services.

> **Status: preliminary research complete; technical validation pending.** Project documentation and GitHub setup are complete. No simulator, training pipeline, tests or benchmarks have been run locally. The simulator foundation remains undecided.

## Previous engine validation plan (deferred)

**R08 candidate discovery is complete. Deferred: R04 + R01 — validate Brokenwings and riftgym.** See the [14-candidate register and shortlist](docs/R08_ALTERNATIVE_ENGINES.md). Compare mechanics coverage, licensing, reproducible builds, RL integration effort, modernization cost and measured throughput before selecting an engine.

The earlier independent C# engine proposal remains a candidate. The final architecture decision targets December 14, 2026 after source comparison, dependency/license checks, builds, baseline runs and benchmarks. See the [research findings](docs/RESEARCH.md), [task board](docs/TASKS.md) and [decision log](docs/DECISIONS.md).

The provisional MVP target is March 1, 2027 at 8–12 hours/week, for non-commercial research. The first objective is a reproducible environment to train and evaluate our own agents. Full 5v5 is later research. Jax and Renekton remain initial champion targets on one explicitly documented patch.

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

Read the [project brief](docs/PROJECT_BRIEF.md), [roadmap](ROADMAP.md) and [task board](docs/TASKS.md). The next research assignment is MS-R05 detailed publication analysis; installation and execution instructions will be added after actual reproduction.

| Document | Purpose |
| --- | --- |
| [Project brief](docs/PROJECT_BRIEF.md) | Original requirements and links to current direction |
| [Development plan](docs/DEVELOPMENT_PLAN.md) | MVP assumptions, evidence labels and knowledge organization |
| [Decision log](docs/DECISIONS.md) | Accepted decisions and open simulator choice |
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

Research references: [MiscellaneousStuff blog](https://miscellaneousstuff.github.io/) · [MS research index](Research/MiscellaneousStuff/MS00%20Research%20Index.md) · [Research links and progress-documentation approach](docs/MS_DOCUMENTATION_APPROACH.md).
