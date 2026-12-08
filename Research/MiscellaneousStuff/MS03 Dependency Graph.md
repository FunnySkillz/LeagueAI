# MS-R03 — Source code and dependencies
Research date: 2026-12-08. Status: **Partial — supplied source inspection underway.**
Source: [original MS-R03 attachment](../../docs/sources/MS_R03_SOURCE_ANALYSIS_2026-12-08.md).
The supplied researcher reports direct code inspection. This documentation import has not independently checked those files or executed the simulator. Source links target main, not pinned commits.

## Principal finding
riftgym provides the Gymnasium interface, observation processing, communication and training infrastructure. It does not itself contain the game simulation engine.

## Reported dependency flow
```mermaid
flowchart LR
  Trainer["PPO / self-play trainer"] --> Gym["Gymnasium wrapper"]
  Gym --> Encoding["Observation encoding and masks"]
  Gym --> Session["Environment/session/protocol"]
  Session <-->|"newline-delimited JSON over TCP"| Engine["External Brokenwings simulator"]
  Docker["Docker orchestration"] -.-> Engine
```

This diagram summarizes the supplied architecture; exact call paths, revision compatibility and synchronization semantics remain to be verified.

## Source pointers
| File | Reported responsibility |
| --- | --- |
| [pyproject.toml](https://github.com/MiscellaneousStuff/riftgym/blob/main/pyproject.toml) | Package metadata and dependencies |
| [lol_gym.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/lol_gym.py) | Gymnasium environment |
| [encoding.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/lib/encoding.py) | Observations and masks |
| [multilane.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/multilane.py) | Parallel combat environments |
| [lol_env.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/lol_env.py) | Simulator operations |
| [session.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/session.py) | Session handling |
| [rewards.py](https://github.com/MiscellaneousStuff/riftgym/blob/main/src/riftgym/env/rewards.py) | Combat rewards |

## Reported package configuration
Version 0.0.1, pre-alpha, Python >=3.11.
| Dependency | Reported minimum |
| --- | --- |
| Gymnasium | 1.0 |
| NumPy | 1.26 |
| Stable-Baselines3 | 2.4 |
| sb3-contrib | 2.4 |
| PyTorch | 2.2 |
| TensorBoard | 2.10 |
| pytest | 8 |

These are supplied configuration findings, not installed versions or a validated compatible lockfile.

## Protocol and combat interface
The supplied inspection identifies newline-delimited JSON over TCP and operations claim, reset, move, attack, spell, level_spell and force_start. A different backend could potentially implement the interface; semantic compatibility is not established by matching message names.
Reported observations contain 110 features: 55 per champion side, also described as 14 champion attributes plus 96 projectile attributes. Preserve both descriptions pending exact schema verification. Actions comprise eight movement directions, attack and four abilities; the interface is primarily Ezreal combat-oriented.

## Reported reward mapping
| Event | Reward |
| --- | --- |
| Deal 100 damage | +1 |
| Receive 100 damage | -1 |
| Kill opponent | +10 |
| Die | -10 |
| Gain 100 gold | +1 |
| Restore 100 own HP | +1 |

Confirm exact formulas, normalization, timing and terminal handling against a pinned revision before reuse. This is a candidate baseline, not an adopted LeagueAI reward.

## Potential problems identified in supplied inspection
| Concern | Supplied severity | Validation needed |
| --- | --- | --- |
| State may predate the action just performed | Critical | Trace action/state ordering and step synchronization |
| Python seed does not guarantee engine determinism | High | Trace seed propagation and replay identical actions |
| Limited champion attributes and Ezreal-specific actions | High | Map mechanics against Jax/Renekton requirements |
| Historical opponent sampling | Medium | Verify sampling and evaluation separation |
| Potential unbounded observation queues | Medium | Inspect bounds/backpressure and delayed consumers |
| Gold reward includes passive income | Medium | Separate reward sources and behavioral effects |
| TCP has no authentication | Low for local research | Establish actual binding/exposure and intended local deployment |

These are hypotheses from source inspection, not reproduced bugs.

## Remaining work
Pin upstream commits; complete cross-repository dependency mapping; verify licenses, backend source/image availability, runtime compatibility, checkpoints and browser demo artifacts.
The attachment's statement that its research environment lacked Docker/.NET describes that researcher's environment, not this computer.
See [reuse matrix](MS03A%20Module%20Reuse%20Matrix.md). MS-R03 remains partial; the supplied next assignment is MS-R04.
