## **1. Research results**

I inspected the actual GitHub README and LICENSE files. There is one particularly important finding: **we should not blindly fork his old C# game server.**

His newer reinforcement learning infrastructure is more attractive as a foundation for our project.

| Repository                                                                                                          | Technology        | League version | License    | Decision                    |
| ------------------------------------------------------------------------------------------------------------------- | ----------------- | -------------- | ---------- | --------------------------- |
| [riftgym](https://github.com/MiscellaneousStuff/riftgym?utm_source=chatgpt.com)                                     | Python            | 2011           | MIT        | Reuse                       |
| [LeagueSandbox-RL-Learning](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning?utm_source=chatgpt.com) | C#                | 4.20 (2014)    | AGPL-3.0   | Reference / benchmark       |
| [pylol](https://github.com/MiscellaneousStuff/pylol?utm_source=chatgpt.com)                                         | Python            | 4.20           | MIT        | Reference                   |
| [lolgym](https://github.com/MiscellaneousStuff/lolgym?utm_source=chatgpt.com)                                       | Python            | 4.20           | MIT        | Reference                   |
| [LoLRLE](https://github.com/MiscellaneousStuff/LoLRLE?utm_source=chatgpt.com)                                       | Python            | Legacy         | MIT        | Reference                   |
| [tlol-py](https://github.com/MiscellaneousStuff/tlol-py?utm_source=chatgpt.com)                                     | Python            | 13.23          | MIT        | Potential dataset utilities |
| [tlol](https://github.com/MiscellaneousStuff/tlol?utm_source=chatgpt.com)                                           | Python / datasets | Seasons 11–13  | Unverified | Optional                    |
| [brokenwings](https://github.com/MiscellaneousStuff/brokenwings?utm_source=chatgpt.com)                             | Game server       | 2011           | Unverified | Potential benchmark         |

AGPL is not necessarily a problem for an open-source project, but it introduces copyleft obligations if we distribute modified software or make a modified version available to users over a network. An independently implemented engine gives us more flexibility.

## **2. What we should learn from his latest research**

I also found his four research articles published between November 2 and November 13, 2026:

| Article                                                                                                                                                     | Focus                                 |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| [Part 1 – Background](https://miscellaneousstuff.github.io/2026/11/02/superhuman-league-of-legends-part-1-background.html?utm_source=chatgpt.com)           | Existing game engines and AI research |
| [Part 2 – Brokenwings 1v1](https://miscellaneousstuff.github.io/2026/11/03/superhuman-league-of-legends-part-2-brokenwings.html?utm_source=chatgpt.com)     | Accelerated simulation and training   |
| [Part 3 – Patch 26.19](https://miscellaneousstuff.github.io/2026/11/04/superhuman-league-of-legends-part-3-live.html?utm_source=chatgpt.com)                | Modern League simulation              |
| [Part 4 – Brokenwings 5v5](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html?utm_source=chatgpt.com) | Full-game AI training                 |

His research reinforces the importance of building a fast simulator rather than emulating an entire game server, including its legacy networking and client functionality.

## **3. Architecture decision**

| Approach                                      | Development effort | Modern League compatibility | Independence |
| --------------------------------------------- | ------------------ | --------------------------- | ------------ |
| A. Extend LeagueSandbox                       | High               | Low initially               | Medium       |
| B. Extend riftgym with Brokenwings            | Low initially      | Low                         | Low          |
| C. Own C# simulator + reuse RL infrastructure | Medium initially   | High potential              | High         |

**We should choose option C**, while using option B to reproduce his existing results if the Docker image is still accessible.

This gives us ownership of the most important component: the simulation engine.

### **Proposed architecture**

Riot's Data Dragon provides versioned champion, item and rune data. However, it does not provide a complete executable specification of champion abilities. We will still need to implement and validate those mechanics ourselves.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://support-developer.riotgames.com\&sz=32)

Developer Relations+1



## **4. Updated master prompt for Codex**

I've replaced the open-ended research assignment with a specific architecture decision and concrete implementation tasks. Codex should now focus on execution instead of repeating our research.

# LeagueAI — Independent League of Legends AI Research Platform

## 1. Project objective

Build an independent, high-performance League of Legends simulation and reinforcement learning platform.

The long-term objective is to train AI agents capable of learning champion combat, trading, farming, positioning, itemization, decision-making and eventually full 5v5 gameplay.

The project must operate in an independent offline simulation environment without requiring the official Riot Games client.

## 2. Completed preliminary research

Research conducted on December 8, 2026.

### Existing repositories

- [https://github.com/MiscellaneousStuff/riftgym](https://github.com/MiscellaneousStuff/riftgym)
  - MIT license.
  - Python 3.11+, Gymnasium, NumPy, Stable-Baselines3.
  - Provides reinforcement learning environments, Docker orchestration, evaluation, parallel training, action masking and self-play.
  - Currently documented around the Brokenwings simulator.
  - Primary candidate for reusable reinforcement learning infrastructure.
- [https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning)
  - AGPL-3.0 license.
  - C# game server targeting League patch 4.20.
  - Legacy .NET Core 3.0 infrastructure.
  - Contains historical implementations of game mechanics.
  - Use as an architectural reference or separate benchmark.
  - Do not directly incorporate AGPL source into our independent engine without an explicit licensing decision.
- [https://github.com/MiscellaneousStuff/pylol](https://github.com/MiscellaneousStuff/pylol)
  - MIT license.
  - Python interface for the legacy LeagueSandbox RL environment.
  - Useful as historical reference for simulation interfaces.
- [https://github.com/MiscellaneousStuff/lolgym](https://github.com/MiscellaneousStuff/lolgym)
  - MIT license.
  - Legacy OpenAI Gym integration.
  - Reference only; prefer modern Gymnasium infrastructure.
- [https://github.com/MiscellaneousStuff/LoLRLE](https://github.com/MiscellaneousStuff/LoLRLE)
  - MIT license.
  - Historical distributed PPO implementation.
  - Reference only; avoid unnecessarily maintaining obsolete dependencies.
- [https://github.com/MiscellaneousStuff/tlol-py](https://github.com/MiscellaneousStuff/tlol-py)
  - MIT license.
  - Dataset processing and machine learning utilities targeting patch 13.23.
  - Potentially reusable for future offline dataset processing.
- [https://github.com/MiscellaneousStuff/tlol](https://github.com/MiscellaneousStuff/tlol)
  - Historical replay datasets and analysis notebooks.
  - Dataset usage rights and availability require separate verification.
- [https://github.com/MiscellaneousStuff/brokenwings](https://github.com/MiscellaneousStuff/brokenwings)
  - Repository contents returned HTTP 404 during preliminary research.
  - Source code availability and license are unverified.
  - A public Docker image is documented by riftgym:\
    ghcr.io/miscellaneousstuff/brokenwings:release
  - Image availability and redistribution rights require verification.
  - Do not make our primary architecture dependent on this image.

### Research publications

Read the following publications for technical background:

- [https://miscellaneousstuff.github.io/2026/11/02/superhuman-league-of-legends-part-1-background.html](https://miscellaneousstuff.github.io/2026/11/02/superhuman-league-of-legends-part-1-background.html)
- [https://miscellaneousstuff.github.io/2026/11/03/superhuman-league-of-legends-part-2-brokenwings.html](https://miscellaneousstuff.github.io/2026/11/03/superhuman-league-of-legends-part-2-brokenwings.html)
- [https://miscellaneousstuff.github.io/2026/11/04/superhuman-league-of-legends-part-3-live.html](https://miscellaneousstuff.github.io/2026/11/04/superhuman-league-of-legends-part-3-live.html)
- [https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html)

The most important research direction is accelerated headless simulation combined with parallel reinforcement learning.

Do not assume the author's newer private or unpublished implementations are available to us.

### Documented riftgym capabilities

- Discrete action space with 13 actions.
- Observation vector with 110 features.
- Movement in eight directions.
- Auto-attacks and four champion abilities.
- Action masking for mana and cooldown restrictions.
- Parallel environments.
- Maskable PPO.
- Checkpoint management.
- Experimental historical opponent sampling.
- Docker-based simulator orchestration.
- Seeded resets.
- TensorBoard logging.

The documented baseline achieved approximately 77% wins against the engine behavior-tree opponent over 100 episodes. This is an upstream reported result, not an independently reproduced result.

## 3. Architecture decision

The selected approach is:

Build an independent lightweight C# simulation engine and reuse applicable MIT-licensed reinforcement learning infrastructure from riftgym.

Do not build a complete League client/server emulator.

Do not inherit obsolete networking protocols, rendering dependencies, lobby systems or client infrastructure.

Maintain compatibility with relevant riftgym concepts where practical, but do not unnecessarily reproduce its engine-specific interfaces.

The architecture must remain independent of the availability of Brokenwings.

Use Brokenwings only as an optional research baseline.

## 4. Technology stack

- .NET 10 LTS.
- C#.
- xUnit.
- BenchmarkDotNet.
- Python 3.11 or newer, subject to dependency compatibility.
- Gymnasium.
- NumPy.
- Stable-Baselines3.
- sb3-contrib MaskablePPO.
- PyTorch.
- pytest.
- TensorBoard.
- Docker.
- GitHub Actions.

Future components:

- ASP.NET Core.
- Angular.
- Angular Material.
- PostgreSQL.
- EF Core.
- SignalR.

Do not implement future components until the simulation and training pipeline are functional.

## 5. Initial project structure

```
LeagueAI/
    src/
        LeagueAI.Simulation/
        LeagueAI.Champions/
        LeagueAI.Contracts/
        LeagueAI.Host/
        LeagueAI.Benchmarks/
    tests/
        LeagueAI.Simulation.Tests/
        LeagueAI.Champions.Tests/
        LeagueAI.Integration.Tests/
    python/
        leagueai/
        tests/
        training/
    data/
        champions/
        items/
        patches/
    third_party/
    benchmarks/
    docs/
    docker/
    scripts/
    .github/workflows/
    LeagueAI.sln
    README.md
    ROADMAP.md
    AGENTS.md
    THIRD_PARTY_NOTICES.md
```

Adapt the structure when justified, but avoid unnecessary abstraction and empty projects.

## 6. Simulation architecture

Implement a headless, deterministic simulation engine.

Requirements:

- Fixed simulation ticks.
- Configurable ticks per second.
- Simulation time independent of wall-clock time.
- Accelerated execution without real-time sleeps.
- Deterministic random number generation.
- Configurable random seeds.
- Multiple independent simulation instances.
- Structured champion actions.
- Versioned observation contracts.
- Game-state snapshots.
- Fast episode resets.
- No database or HTTP dependencies in the simulation loop.
- No rendering requirements.
- No official Riot client dependency.
- Minimal allocations in performance-critical loops.

Use simple, measurable data structures initially.

Do not introduce ECS, unsafe code, native interop or complex optimization frameworks without benchmark evidence.

### Core interface

The engine should expose operations conceptually equivalent to:

```
Reset(seed, scenario)
Step(actions, ticks)
GetObservation(agentId)
GetActionMask(agentId)
GetSnapshot()
IsTerminated()
```

The final interface should use strongly typed C# contracts.

### Python integration

Initially use a persistent local simulation host with a simple versioned request/response protocol.

Evaluate local TCP or binary IPC.

Support batched requests to reduce interprocess overhead.

Avoid launching a new .NET process for every simulation episode.

Benchmark the transport before implementing shared memory or native bindings.

## 7. Development phases

### Phase 0 — Dependency verification and project initialization

Preliminary research and architecture selection have been completed.

Perform only the remaining implementation-oriented checks:

1. Verify repository availability.
2. Record exact upstream commit hashes.
3. Inspect riftgym source structure.
4. Identify reusable engine-independent modules.
5. Verify Python dependency compatibility.
6. Verify all applicable licenses and notices.
7. Check whether the documented Brokenwings Docker image can be retrieved.
8. Attempt the upstream evaluation if an authorized compatible image and checkpoint are available.

If Brokenwings is unavailable, document the blocker and proceed immediately with the independent simulator.

Do not spend excessive time repairing legacy projects.

### Phase 1 — Minimal playable simulation

Build a deterministic 2D arena.

Implement:

- Two opposing entities.
- Position and movement speed.
- Movement in eight directions.
- Stay-idle action.
- Health and mana.
- Attack range.
- Auto-attacks.
- Attack damage.
- Attack cooldowns.
- Physical damage mitigation.
- Death.
- Episode termination.
- Configurable starting positions.
- Deterministic resets.

Provide a console demonstration where two scripted agents fight until one dies or the episode times out.

Write tests for movement, damage, attack range, cooldowns and termination.

### Phase 2 — Full combat mechanics

Implement:

- Physical, magic and true damage.
- Armor and magic resistance.
- Attack speed.
- Attack windup.
- Attack resets.
- Spell casting.
- Spell cooldowns.
- Targeted abilities.
- Directional abilities.
- Area-of-effect abilities.
- Projectiles.
- Buffs and debuffs.
- Crowd control.
- Shields and healing.
- Resource systems.
- Collision detection.
- Death and respawn.

Use a deterministic event ordering strategy.

Add unit and integration tests for interactions between mechanics.

### Phase 3 — Champion implementations

Initially target:

- Jax.
- Renekton.

Select and pin one modern League patch. Prefer patch 26.19 for comparison with the referenced research if reliable data is available.

Do not silently substitute another patch.

Use versioned Data Dragon data and other appropriately authorized public documentation.

Implement champion-specific mechanics separately from the core engine.

Jax:

- Passive attack-speed stacking.
- Q targeted leap.
- W empowered attack and reset.
- E dodge, damage and stun.
- R passive and active effects.

Renekton:

- Fury generation and consumption.
- Q damage and healing.
- W attacks and stun.
- E dash and recast conditions.
- R health, damage aura and fury effects.

Verify exact mechanics against the selected patch.

Document uncertain or incomplete behavior.

Write regression tests for each ability, including empowered abilities and interactions.

Do not invent damage values, timings or ability effects.

### Phase 4 — Reinforcement learning integration

Expose the C# simulator through a Python Gymnasium environment.

Reuse suitable riftgym modules under the MIT license.

Implement:

- Observation encoding.
- Discrete action space.
- Action masks.
- Episode rewards.
- Termination and truncation.
- Seeded resets.
- Random agents.
- Scripted baseline agents.
- Stable-Baselines3 integration.
- MaskablePPO.
- TensorBoard logging.
- Model checkpoints.
- Evaluation commands.

Do not blindly copy the original 13-action and 110-feature spaces.

Design action and observation spaces around the mechanics of Jax and Renekton.

Ensure all required abilities can be represented.

Validate the environment using Gymnasium-compatible checks.

### Phase 5 — Self-play

Implement:

- Agent versus agent combat.
- Historical opponent checkpoints.
- Opponent diversification.
- Randomized starting conditions.
- Independent evaluation seeds.
- Training and evaluation separation.
- Win-rate tracking.
- Elo-based evaluation.
- Multiple scripted baseline difficulties.

Detect reward hacking and simulator exploits.

Ensure evaluation cannot be inflated by training and testing against identical conditions.

### Phase 6 — Performance

Measure:

- Simulation ticks per second.
- Agent steps per second.
- Concurrent simulation instances.
- CPU utilization.
- Memory utilization.
- IPC latency.
- Training throughput.

Benchmark 1, 8, 32 and 128 environments.

Separate simulator performance from policy inference and training performance.

Optimize measured bottlenecks before adding architectural complexity.

The upstream research demonstrates why simulation throughput is critical. Its reported throughput is a comparison point, not an acceptance criterion until workloads are comparable.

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

Introduce mechanics incrementally and add regression tests before training on them.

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

Use ASP.NET Core and SignalR where appropriate.

## 8. Data sources and licensing

Primary data source:

- [https://developer.riotgames.com/docs/lol](https://developer.riotgames.com/docs/lol)
- Riot Data Dragon.

Additional sources must be evaluated for accuracy, licensing and permitted usage.

Maintain source provenance for champion attributes, abilities, items and mechanics.

Record:

- Patch version.
- Source URL.
- Retrieval date.
- Verification status.
- Known discrepancies.

Data Dragon is not a complete specification of runtime game mechanics.

Do not distribute unauthorized Riot assets, proprietary game clients or extracted proprietary server code.

Preserve applicable third-party copyright and license notices.

Do not integrate live-game automation, memory reading, anti-cheat bypasses or ranked-game bots.

Keep this project an independent offline research environment.

## 9. Engineering rules

- Prefer working software over speculative architecture.
- Reuse existing code only when legally and technically appropriate.
- Maintain automated tests.
- Keep commits small and logically separated.
- Document technical decisions.
- Never fabricate benchmarks.
- Avoid premature microservices.
- Avoid premature frontend development.
- Explicitly record blockers.
- Maintain ROADMAP.md.
- Maintain AGENTS.md.
- Maintain THIRD_PARTY_NOTICES.md.
- Pin external dependencies.
- Ensure reproducible training configurations.
- Document all intentional deviations from real League mechanics.

## 10. Immediate assignment

Execute Phase 0 dependency verification and Phase 1 implementation.

Do not repeat the entire preliminary research process.

Create:

1. README.md
2. ROADMAP.md
3. AGENTS.md
4. THIRD_PARTY_NOTICES.md
5. docs/RESEARCH.md
6. docs/ARCHITECTURE.md
7. docs/DECISIONS.md
8. Working .NET solution.
9. Minimal deterministic simulation engine.
10. Automated simulation tests.
11. Console simulation demonstration.
12. Initial simulation benchmark.

Then execute:

- Dependency restoration.
- Compilation.
- Unit tests.
- Integration tests.
- Scripted combat demonstration.
- Initial benchmarks.

### Phase 1 acceptance criteria

- Two entities can fight autonomously inside the offline simulation.
- Valid actions affect game state.
- Attacks respect range and cooldown restrictions.
- Physical damage respects armor.
- An episode terminates correctly.
- Identical seeds and actions reproduce identical results.
- Independent simulation instances do not interfere with each other.
- No official League client is required.
- The project builds successfully.
- Automated tests pass.
- Benchmark results are measured rather than estimated.

At completion, report:

- Files created.
- Dependencies installed.
- Reusable upstream modules identified.
- Architecture implemented.
- Build results.
- Test results.
- Actual benchmark results.
- Known limitations.
- Next implementation tasks.

Do not implement the frontend, complete champion mechanics or distributed training during this initial execution.

Establish a verified, working technical foundation first.

## **5. What remains unverified**

- Whether the Brokenwings Docker image can still be downloaded.
- Whether his trained model checkpoints are publicly accessible.
- Whether the newer Rust simulator source will become public.
- Actual compilation, compatibility and performance of the upstream repositories.
- Exact source-level portability of the riftgym modules.

I verified the repository documentation and licenses, but did not compile or execute the upstream simulators.

**We have enough information to begin independently.** None of these outstanding questions needs to prevent us from implementing our first C# simulation engine.