# **MS-R03 — Source code and dependency analysis**

**Research date:** December 8, 2026\
**Status:** Source inspection underway.

I have inspected the actual implementation of `riftgym`, rather than relying solely on its README.

The most important finding is that **riftgym does not contain a game simulation engine.** It contains the environment interface, training infrastructure, observation processing and communication layer for an external simulator.

That distinction determines what we can reuse.

## **1. riftgym source code**

\| Source file | Responsibility | Reusability |\
\|---|---|---|---|\
\| [pyproject.toml](https://github.com/MiscellaneousStuff/riftgym/blob/main/pyproject.toml?utm_source=chatgpt.com) | Dependencies and configuration | High |\
\| [lol_gym.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/lol_gym.py?utm_source=chatgpt.com) | Gymnasium environment | High, with modifications |\
\| [encoding.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/lib/encoding.py?utm_source=chatgpt.com) | Observations and action masks | Medium |\
\| [multilane.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/multilane.py?utm_source=chatgpt.com) | Parallel combat environments | High, with compatible backend |

The project is version `0.0.1`, classified as pre-alpha, and requires Python 3.11 or newer.

### **Dependencies**

| Package           | Minimum version | Purpose              |
| ----------------- | --------------- | -------------------- |
| Gymnasium         | 1.0             | RL environment       |
| NumPy             | 1.26            | Numerical processing |
| Stable-Baselines3 | 2.4             | Training             |
| sb3-contrib       | 2.4             | Maskable PPO         |
| PyTorch           | 2.2             | Neural networks      |
| TensorBoard       | 2.10            | Training metrics     |
| pytest            | 8               | Testing              |

These are directly verified from the repository's package configuration, not assumed dependencies.

## **2. How the simulation communicates with the AI**

I identified the actual communication protocol between `riftgym` and Brokenwings.

The interface uses newline-delimited JSON messages over TCP. This is good news for us because the training infrastructure is not inherently restricted to a particular programming language.

We could theoretically connect another C#, Rust or C++ simulator by implementing a compatible interface.

### **Verified communication operations**

| Operation     | Purpose                       |
| ------------- | ----------------------------- |
| `claim`       | Assign a champion to an agent |
| `reset`       | Reset the simulation          |
| `move`        | Move a champion               |
| `attack`      | Attack an entity              |
| `spell`       | Cast an ability               |
| `level_spell` | Upgrade an ability            |
| `force_start` | Start the simulation          |

Source: [lol_env.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/lol_env.py?utm_source=chatgpt.com), [session.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/session.py?utm_source=chatgpt.com).

## **3. What we can learn from his AI implementation**

The existing observation vector contains 110 features.

### **Neural network input**

**Our champion**

55 features

**Opponent**

55 features

14 champion attributes

96 projectile attributes

The policy can choose between eight movement directions, auto-attacking and four abilities.

It is a compact combat-training environment primarily designed around Ezreal. It is not a general-purpose League AI interface yet.

### **Reward function**

I also found his actual combat reward implementation.

| Event                       | AI reward |
| --------------------------- | --------- |
| Deal 100 damage to opponent | +1        |
| Receive 100 damage          | −1        |
| Kill opponent               | +10       |
| Die                         | −10       |
| Gain 100 gold               | +1        |
| Restore 100 own HP          | +1        |

Source: [rewards.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/rewards.py?utm_source=chatgpt.com).

This is a valuable starting point, although it will need modification for farming, wave management, objectives and team play.

## **4. Which components we can directly reuse**

After inspecting additional source files, including the PPO trainer and self-play implementation, I established the following reuse matrix.

| Component            | Decision | Required work                  |
| -------------------- | -------- | ------------------------------ |
| `snapshot_pool.py`   | Reuse    | Minor integration              |
| `thread_vec_env.py`  | Reuse    | Performance validation         |
| `protocol.py`        | Reuse    | Compatible backend             |
| `rewards.py`         | Adapt    | Improve reward functions       |
| `encoding.py`        | Adapt    | Support additional champions   |
| `lol_gym.py`         | Adapt    | Improve action space           |
| `session.py`         | Adapt    | Verify synchronization         |
| `multilane.py`       | Adapt    | Support alternative simulators |
| `trainer.py`         | Adapt    | Decouple simulator dependency  |
| Docker orchestration | Reuse    | Compatible container image     |
| Legacy PyLoL         | Fallback | Modernize dependencies         |

The good news is that we already have a substantial foundation for our Python training infrastructure.

## **5. Problems discovered in his implementation**

These are potential improvements identified directly from the source code.

| Problem                                                               | Severity               |
| --------------------------------------------------------------------- | ---------------------- |
| Returned game state may not reflect the action just performed         | Critical               |
| Seeded Python RNG does not guarantee deterministic simulation         | High                   |
| Limited champion observation attributes                               | High                   |
| Actions specifically tailored to Ezreal                               | High                   |
| Historical opponent sampling requires further validation              | Medium                 |
| Potential unbounded observation queues                                | Medium                 |
| Reward function does not distinguish farming from passive gold income | Medium                 |
| TCP interface lacks authentication                                    | Low for local research |

The asynchronous action handling is particularly important. If the AI receives outdated game states after performing an action, it could learn incorrect relationships between actions and outcomes.

## **6. Updated Obsidian vault**

Download LeagueAI Vault — MS-R03⁠

The vault now contains **36 interconnected notes**, including the new source-level documentation:

- `MS03 Dependency Graph.md`
- `MS03A Module Reuse Matrix.md`

Both contain direct source-code links, architectural findings and outstanding verification tasks.

## **7. Overall research progress**

| ID     | Assignment                   | Status    |
| ------ | ---------------------------- | --------- |
| MS-R01 | Repository inventory         | Completed |
| MS-R02 | Development timeline         | Completed |
| MS-R03 | Source code and dependencies | Partial   |
| MS-R04 | Datasets and models          | Next      |
| MS-R05 | Detailed research findings   | Pending   |
| MS-R06 | Reusable components          | Pending   |
| MS-R07 | Architecture decision        | Pending   |

**Remaining blockers:** Brokenwings source availability, Docker image availability and runtime compatibility. My execution environment also lacks Docker and .NET, so I could not independently execute the simulation.

## **Next task: MS-R04**

Investigate all available datasets, trained models, checkpoints and browser-based demonstrations.

This is particularly interesting because we might already have enough training data and existing models to skip a substantial portion of the initial AI development.