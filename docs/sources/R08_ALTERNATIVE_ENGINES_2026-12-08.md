# **R08 — Alternative simulation engines**

**Research date:** December 8, 2026\
**Status:** Candidate discovery completed; technical validation outstanding.

There are more options than we originally identified. In particular, Brokenwings has publicly accessible source forks outside GitHub, and there are smaller combat simulators that could help us implement modern champion mechanics.

## **1. Discovered repositories**

| ID     | Project                                                                                                    | Technology       | Purpose                         | Priority  |
| ------ | ---------------------------------------------------------------------------------------------------------- | ---------------- | ------------------------------- | --------- |
| R08-01 | [Brokenwings](https://gitgud.io/SSL/brokenwings/-/tree/master?utm_source=chatgpt.com)                      | C#               | Season 1 game server            | Very high |
| R08-02 | [LeagueSandbox RL](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning?utm_source=chatgpt.com) | C# / Python      | RL-ready patch 4.20 server      | Very high |
| R08-03 | [LoLServer](https://github.com/phillipchain/LoLServer?utm_source=chatgpt.com)                              | C#               | MOBA game server framework      | High      |
| R08-04 | [league-sim](https://github.com/chaodhib/league-sim?utm_source=chatgpt.com)                                | Rust / WASM      | Champion and item simulation    | High      |
| R08-05 | [Chronobreak](https://github.com/Shadoukita/Chronobreak?utm_source=chatgpt.com)                            | C#               | Legacy server proof of concept  | Medium    |
| R08-06 | [LeagueSandbox](https://github.com/LeagueSandbox/GameServer?utm_source=chatgpt.com)                        | C#               | Original patch 4.20 server      | Medium    |
| R08-07 | [LeagueOfLegendsV2](https://github.com/Louisdelez/LeagueOfLegendsV2?utm_source=chatgpt.com)                | Mixed            | Modern client emulator research | Low       |
| R08-08 | [lolsim](https://github.com/eseidel/lolsim?utm_source=chatgpt.com)                                         | Combat simulator | Simplified champion combat      | Medium    |
| R08-09 | [Rift Clash](https://github.com/JaronKBragg7337/rift-clash?utm_source=chatgpt.com)                         | TypeScript       | Independent MOBA implementation | Medium    |

The most promising discovery is **Brokenwings source availability on GitLab**, although these forks are not necessarily identical to the version MiscellaneousStuff used for training.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://gitgud.io\&sz=32)

GitLab+2



## **2. Detailed findings**

### **R08-01 — Brokenwings**

This remains our strongest candidate for reproducing MiscellaneousStuff's research.

- Existing Season 1 game mechanics.
- C# architecture derived from LeagueSandbox.
- Multiple publicly indexed source forks.
- Existing integration with `riftgym` in MiscellaneousStuff's version.
- Existing 1v1 and 5v5 research results.

**Blocker:** The publicly indexed forks may lack his RL bridge and performance modifications. Their licenses and the provenance of included game scripts must also be verified.

### **R08-02 — LeagueSandbox RL**

Our strongest previously identified fallback.

- AGPL-3.0 license.
- Existing Redis-based RL interface.
- Can operate without rendering the game client, according to PyLoL documentation.
- Existing Python integration.
- Based on patch 4.20.

However, the original LeagueSandbox project was archived following a cease-and-desist from Riot Games in August 2022. We need to distinguish independently licensed code from potentially unauthorized game content.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+2



### **R08-04 — league-sim**

A particularly interesting MIT-licensed Rust project.

It implements damage simulation, item combinations, ability sequences and a game-data parser.

Unfortunately, it currently documents support for only Kha'Zix and stationary targets.

**Decision:** Potentially reuse its damage and data-processing components, but not as our primary engine.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



### **R08-09 — Rift Clash**

This is an interesting alternative to the legacy server ecosystem.

Its documentation describes:

- Headless 5v5 simulation.
- 16 independently implemented champions.
- More than 60 items.
- Minion waves and last-hitting.
- Jungle objectives.
- Pathfinding and collision detection.
- Crowd control and skillshots.
- Scripted AI opponents.

It uses TypeScript and provides an independent simulation without requiring the League client.

**Blocker:** No explicit license was visible in the repository listing. We cannot assume we have permission to incorporate its code. Its fidelity to actual League mechanics is also unverified.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



## **3. Additional research discoveries**

We should not limit our AI research exclusively to League of Legends implementations.

| ID     | Project                                                                                 | Potential benefit                                                        |
| ------ | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| R08-10 | [Project Taric](https://github.com/Estaed?utm_source=chatgpt.com)                       | Headless League bot-lane RL research; repository availability unverified |
| R08-11 | [Honor of Kings AI](https://github.com/tencent-ailab/hok_env?utm_source=chatgpt.com)    | Professional MOBA reinforcement learning infrastructure                  |
| R08-12 | [Mini Honor of Kings](https://github.com/tencent-ailab/mini-hok?utm_source=chatgpt.com) | Lightweight multi-agent training                                         |
| R08-13 | [MOBA-Env](https://github.com/aagrawal05/MOBA-Env?utm_source=chatgpt.com)               | Unity and C# ML-Agents implementation                                    |
| R08-14 | [ReyEngine](https://github.com/TheKillerey/ReyEngine?utm_source=chatgpt.com)            | Modern League asset and champion simulation research                     |

Tencent's research is particularly relevant because it addresses similar AI training problems using an officially authorized MOBA environment.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+3



## **4. Final shortlist**

Based on the documented functionality, I would investigate these five projects first.

| Evaluation criteria     | Brokenwings | LeagueSandbox RL | Rift Clash   | league-sim | Mini HoK   |
| ----------------------- | ----------- | ---------------- | ------------ | ---------- | ---------- |
| Actual League mechanics | Yes, legacy | Yes, legacy      | Approximate  | Partial    | No         |
| Full game simulation    | Reported    | Supported        | Documented   | No         | Simplified |
| Headless execution      | Reported    | Documented       | Documented   | Possible   | Supported  |
| Existing RL integration | Yes\*       | Yes              | Not verified | No         | Yes        |
| License verified        | No          | AGPL-3.0         | No           | MIT        | Pending    |
| Modern League accuracy  | Low         | Low              | Unverified   | Partial    | N/A        |

\\\* MiscellaneousStuff's Brokenwings version, not necessarily the public forks.

### **Order of execution**

1. **Brokenwings + riftgym:** Attempt to reproduce the author's existing research.
2. **LeagueSandbox RL + pylol:** Our fallback with documented RL integration.
3. **Rift Clash:** Evaluate as an independent engine if licensing is resolved.
4. **Mini HoK:** Study its multi-agent learning architecture.
5. **league-sim:** Investigate reusable combat and item mechanics.

I would allocate a maximum of two development days to getting Brokenwings running before moving to the fallback. We should not lose weeks trying to repair inaccessible infrastructure.

## **5. Updated Obsidian vault**

I've expanded our existing research vault from 17 to **31 interconnected Markdown notes**, including individual Zettelkasten entries for all 14 discovered candidates.

Download updated LeagueAI Obsidian Vault⁠

## **6. Research progress**

| Research area               | Status                             |
| --------------------------- | ---------------------------------- |
| R01 — riftgym               | Partial                            |
| R02 — LeagueSandbox RL      | Partial                            |
| R03 — pylol and lolgym      | Partial                            |
| R04 — Brokenwings           | Additional source forks discovered |
| R05 — Historical datasets   | Partial                            |
| R06 — Legacy PPO            | Partial                            |
| R07 — Research publications | Partial                            |
| R08 — Alternative engines   | Discovery completed                |
| R09 — Data and policy       | Partial                            |

**Conclusion:** I have not found a publicly available, verified, complete modern League simulator. However, we now have several credible candidates that could save us substantial development time.

No candidate has been independently compiled or benchmarked yet.

**Next research task: R04 + R01 — Brokenwings and riftgym.** We need to determine exactly how the two communicate, whether the Docker image remains available and how much of the existing training infrastructure we can reuse.