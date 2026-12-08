# **MS-R05 — Detailed analysis of research publications**

**Research date:** December 8, 2026\
**Objective:** Extract a technical blueprint from MiscellaneousStuff's research that we can use for LeagueAI.

I have located all four November publications. Together, they describe the progression from basic reinforcement learning to accelerated full-game simulation.

## **1. Primary research sources**

| ID  | Publication                                                                                                                                                 | Main contribution                          |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| P01 | [Part 1 — Background](https://miscellaneousstuff.github.io/2026/11/02/superhuman-league-of-legends-part-1-background.html?utm_source=chatgpt.com)           | Research methodology                       |
| P02 | [Part 2 — Brokenwings 1v1](https://miscellaneousstuff.github.io/2026/11/03/superhuman-league-of-legends-part-2-brokenwings.html?utm_source=chatgpt.com)     | PPO and accelerated simulation             |
| P03 | [Part 3 — Modern League 26.19](https://miscellaneousstuff.github.io/2026/11/04/superhuman-league-of-legends-part-3-live.html?utm_source=chatgpt.com)        | Modern mechanics and simulation validation |
| P04 | [Part 4 — Brokenwings 5v5](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html?utm_source=chatgpt.com) | Full-game training and optimization        |

**The key finding:** His successful approach is not particularly dependent on a groundbreaking new AI algorithm. The principal advancement is engineering a sufficiently fast and accurate simulation environment.

That is good news for us as software developers.

## **2. Simulation architecture**

His research demonstrates three distinct stages of simulation development.

| Stage             | Implementation | Purpose                         |
| ----------------- | -------------- | ------------------------------- |
| Reference engine  | C#             | Establish correct game behavior |
| FastSim           | Python + Numba | Accelerated training            |
| Optimized FastSim | Rust           | Large-scale parallel training   |

The central methodology is differential testing: execute identical actions in the reference engine and optimized simulator, compare the resulting states, and investigate the first divergence.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://miscellaneousstuff.github.io\&sz=32)

MiscellaneousStuff blog



This should become a fundamental part of our engineering process.

## **3. His latest neural network**

The November 5v5 model uses a recurrent architecture inspired by OpenAI Five.

Model parameters

# **8.07M**

LSTM hidden size

# **512**

Input features per agent

# **2,914**

Decisions per second

# **7.5**

All ten champions share model weights but retain independent recurrent states.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://miscellaneousstuff.github.io\&sz=32)

MiscellaneousStuff blog



### **Evolution of the AI**

| Parameter              | Public riftgym        | Advanced 5v5 model        |
| ---------------------- | --------------------- | ------------------------- |
| Observation dimensions | 110                   | 2,914                     |
| Action structure       | 13 discrete actions   | 4 factorized action heads |
| Memory                 | Feed-forward baseline | LSTM                      |
| Target selection       | Opposing champion     | Entity selection          |
| Gameplay               | 1v1 combat            | 5v5                       |
| Agent coordination     | Not applicable        | Shared policy             |

### **Action space**

The advanced agent selects movement, ability usage and a target independently.

| Action head              | Choices |
| ------------------------ | ------- |
| Horizontal movement      | 9       |
| Vertical movement        | 9       |
| Ability and aim          | 38      |
| Target                   | 55      |
| Theoretical combinations | 169,290 |

Action masks restrict the agent to valid choices.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://miscellaneousstuff.github.io\&sz=32)

MiscellaneousStuff blog



**Our takeaway:** We should design our environment to support expandable observation and action spaces from the beginning, but initially train a much smaller model.

## **4. Training configuration**

I extracted the final 5v5 training parameters from his technical appendix.

| Parameter                | Value     |
| ------------------------ | --------- |
| Algorithm                | PPO       |
| Optimizer                | Adam      |
| Learning rate            | 0.00015   |
| PPO clipping             | 0.2       |
| Discount factor          | 0.999     |
| GAE lambda               | 0.95      |
| Entropy coefficient      | 0.01      |
| Value loss coefficient   | 0.5       |
| Gradient clipping        | 0.5       |
| Parallel games           | 4,096     |
| Agents per game          | 10        |
| Decisions per rollout    | 64        |
| Agent steps per rollout  | 2,621,440 |
| Minibatches per rollout  | 40        |
| PPO epochs               | 1         |
| Current-policy opponents | 80%       |
| Historical opponents     | 20%       |

Source: [P04 — Training configuration](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html?utm_source=chatgpt.com#how-it-is-trained).&#x20;

[image](https://www.google.com/s2/favicons?domain=https://miscellaneousstuff.github.io\&sz=32)

MiscellaneousStuff blog



These are reference parameters for large-scale training, not settings we should blindly copy onto a desktop computer.

## **5. The most valuable finding: simulator bugs**

Four defects undermined several days of his 5v5 training.

| Defect                              | Consequence                        | Our preventive measure     |
| ----------------------------------- | ---------------------------------- | -------------------------- |
| Nexus remained invulnerable         | Games could not finish             | Structure lifecycle tests  |
| Minions accumulated near inhibitors | Lanes stopped progressing          | Pathfinding and wave tests |
| All 192 minion slots were occupied  | New minions stopped spawning       | Entity capacity monitoring |
| Buff allocation exhausted           | Abilities stopped applying effects | Resource lifecycle tests   |

Two defects originated in the reference implementation itself.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://miscellaneousstuff.github.io\&sz=32)

MiscellaneousStuff blog



This means comparing our simulator against another engine is necessary but insufficient. Both implementations can contain the same underlying bug.

**Our automated validation must include complete games and long-duration stress tests, not just individual ability tests.**

## **6. Why imitation learning alone was insufficient**

His modern League experiment produced an important result.

### **Behavioral cloning performance**

Win rate against DuelBot after observation corrections

900 training games

**70%**

15,881 training games

**44%**

Author-reported results in the modern 1v1 simulator.

More training data improved offline action prediction but reduced actual combat performance. Observation inconsistencies explained part of the deterioration.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://miscellaneousstuff.github.io\&sz=32)

MiscellaneousStuff blog



For LeagueAI, imitation learning should be an optional starting point for policies, followed by reinforcement learning and independent gameplay evaluation.

## **7. Engineering principles for LeagueAI**

Based on the research, I propose the following mandatory development rules:

| ID   | Principle                                                         |
| ---- | ----------------------------------------------------------------- |
| EP01 | Reuse existing implementations before writing new ones.           |
| EP02 | Establish simulation correctness before optimizing performance.   |
| EP03 | Make every experiment reproducible.                               |
| EP04 | Validate observation consistency between training and evaluation. |
| EP05 | Evaluate agents against independent opponents.                    |
| EP06 | Test complete games, not just individual mechanics.               |
| EP07 | Measure actual opponent selection during self-play.               |
| EP08 | Detect reward exploitation.                                       |
| EP09 | Separate simulation throughput from learning throughput.          |
| EP10 | Never confuse internal Elo with actual ranked performance.        |

## **8. Updated Obsidian vault**

Download LeagueAI Vault — MS-R05⁠

The vault now contains **43 interconnected notes**, including four new entries:

```
MS05 Research Findings.md
MS05A Training Blueprint.md
MS05B Failure Modes.md
MS05C Reproduction Gates.md
```

The ZIP integrity has been verified.

## **9. Research progress**

**Research sprint**

**71%**

5 of 7 research areas reviewed; runtime verification remains outstanding.

MS-R01

Repository inventory

Completed

MS-R02

Development timeline

Completed

MS-R03

Source code and dependencies

Partial

MS-R04

Datasets and models

Reviewed

MS-R05

Research publications

Completed

MS-R06

Reusable components

Next

MS-R07

Architecture decision

Pending

**MS-R06 is next: identify exactly what we can take from his public work.**

We will consolidate the previous findings into a concrete component inventory, specifying what to clone, reuse, modify or implement ourselves.

The remaining major blocker is still access to his advanced FastSim implementation. We understand its documented architecture, but we do not yet have verified access to its reusable source code or model weights.