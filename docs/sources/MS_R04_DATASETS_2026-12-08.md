# **MS-R04 — Datasets, trained models and checkpoints**

**Research date:** December 8, 2026\
**Status:** Dataset inventory established; runtime verification pending.

I found a significant development that changes our understanding of the available training data.

The Maknee dataset referenced by MiscellaneousStuff has grown substantially beyond the approximately 140,000 replays mentioned in his original repository.

Available replay collection

# **700,000+**

League matches

Dataset size

# **1 TB+**

Decoded replay data

The dataset publisher declares an **Apache 2.0 license**, making it a particularly attractive candidate for our research, subject to the underlying game-data rights.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://huggingface.co\&sz=32)

huggingface.co



## **1. Dataset inventory**

| ID   | Dataset                    | Quantity           | Patch     | Priority |
| ---- | -------------------------- | ------------------ | --------- | -------- |
| DS01 | EarlyFF                    | 191 games          | 11.21     | Low      |
| DS02 | Miss Fortune               | 2,488 games        | 11.21     | Medium   |
| DS03 | Jinx ML                    | 833 games          | 12.2      | High     |
| DS04 | Ezreal pilot               | \~10,000 games     | 13.23     | High     |
| DS05 | Ezreal extended research   | 60,000-game target | 13.23     | Medium   |
| DS06 | Maknee organized replays   | 700,000+ games     | Multiple  | Critical |
| DS07 | Maknee unorganized replays | Unverified         | Season 12 | Low      |
| DS08 | Worlds 2022 final          | 1 game             | 12.18     | Medium   |

The extended Ezreal collection is referenced in his analysis repository, but I have not verified that all 60,000 games are downloadable.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+3



## **2. Most useful dataset for our first experiment**

### **DS03 — Jinx behavioral cloning**

Training frames

# **1,189,786**

Gameplay

# **68.25 hours**

Download size

# **889 MB**

Extracted size

# **7.7 GB**

[Dataset download information](https://github.com/MiscellaneousStuff/tlol?utm_source=chatgpt.com#jinx-dataset-patch-122)

[Existing behavioral cloning implementation](https://github.com/MiscellaneousStuff/tlol-ml?utm_source=chatgpt.com)

This dataset already contains encoded observations and action labels. It could allow us to reproduce a supervised learning experiment without developing any game engine.

However, only 833 of the original 1,395 games were successfully converted. Dataset quality and licensing still require verification.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



## **3. Maknee — Our long-term data foundation**

The most valuable discovery is that Maknee provides both the replay dataset and a processing library.

| Resource                                                                                                                               | Details                                  |
| -------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| [Dataset](https://huggingface.co/datasets/maknee/league-of-legends-decoded-replay-packets?utm_source=chatgpt.com)                      | 700,000+ reported replays                |
| [Replay Gym](https://github.com/Maknee/league-of-legends-decoded-replay-packets-gym?utm_source=chatgpt.com)                            | Python / Gymnasium                       |
| [Sample files](https://huggingface.co/datasets/maknee/league-of-legends-decoded-replay-packets/tree/main/12_22?utm_source=chatgpt.com) | Individual compressed JSONL batches      |
| OpenLeague5                                                                                                                            | Neural network action-prediction example |
| Rust parser                                                                                                                            | Accelerated data processing              |

The first downloadable batch is only 86.6 MB. We do not need to download the entire terabyte to begin experimenting.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://huggingface.co\&sz=32)

huggingface.co+1



The recorded data includes champion movement, spell casts, attacks, damage, item purchases and game-state changes.

**Important distinction:** Replay Gym plays back recorded events. It does not simulate alternative actions. Therefore, it is useful for imitation learning, but it cannot replace Brokenwings for interactive reinforcement learning.

## **4. Existing trained AI models**

| ID   | Model               | Availability                     |
| ---- | ------------------- | -------------------------------- |
| MD01 | riftgym MaskablePPO | Download unverified              |
| MD02 | league5 v40000      | Research results published       |
| MD03 | league6 v64400      | Research results published       |
| MD04 | 5v5 v046575         | Public browser demonstration     |
| MD05 | OpenLeague5         | Example implementation available |

His latest 5v5 model is considerably more sophisticated than the public `riftgym` implementation.

| Parameter            | Public riftgym  | Latest 5v5 research |
| -------------------- | --------------- | ------------------- |
| Observation features | 110             | 2,914               |
| Champions            | 2               | 10                  |
| Decisions per second | \~3.75          | 7.5                 |
| Minion awareness     | Limited         | Yes                 |
| Jungle awareness     | No              | Yes                 |
| Structures           | No              | Yes                 |
| Fog of war           | Not established | Yes                 |

[image](https://www.google.com/s2/favicons?domain=https://miscellaneousstuff.github.io\&sz=32)

MiscellaneousStuff blog+1

The latest model and engine run inside his [public browser demonstration](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html?utm_source=chatgpt.com), but standalone weights and source-code reuse permissions remain unverified.

## **5. Experiments we can perform**

| ID  | Experiment                                | Dependency            |
| --- | ----------------------------------------- | --------------------- |
| E01 | Parse our first recorded match            | Maknee dataset        |
| E02 | Reconstruct champion movement and actions | Replay Gym            |
| E03 | Train a next-action prediction model      | PyTorch               |
| E04 | Reproduce Jinx behavioral cloning         | TLoL-ML               |
| E05 | Train our first PPO combat agent          | Brokenwings + riftgym |
| E06 | Compare imitation learning and RL         | Both pipelines        |

This gives us two independent research tracks. We can begin working with historical gameplay data even if the simulator remains unavailable.

## **6. Updated Obsidian vault**

Download LeagueAI Vault — MS-R04⁠

The vault now contains **39 interconnected notes**.

New entries:

```
MS04 Datasets and Models.md
MS04A Maknee Replay Dataset.md
MS04B Experiment Queue.md
```

## **7. Overall research progress**

| Assignment                              | Status              |
| --------------------------------------- | ------------------- |
| MS-R01 — Repository inventory           | Completed           |
| MS-R02 — Development timeline           | Completed           |
| MS-R03 — Source code and dependencies   | Partial             |
| MS-R04 — Datasets and models            | Inventory completed |
| **MS-R05 — Detailed research findings** | **Next**            |
| MS-R06 — Reusable components            | Pending             |
| MS-R07 — Architecture decision          | Pending             |

**Outstanding blockers:** No datasets or models have been independently downloaded or executed yet. Some older dataset licenses remain unclear.

**Next task: MS-R05.** We will systematically analyze his research publications, including his neural network architecture, training parameters, reward functions, simulation optimizations and failed experiments.

This should give us a concrete technical blueprint for reproducing his work.