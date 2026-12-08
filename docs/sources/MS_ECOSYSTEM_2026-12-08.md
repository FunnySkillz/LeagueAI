Yes. That is the correct approach. We jumped into researching alternative engines before fully understanding what MiscellaneousStuff has already accomplished.

**Our starting point should be his entire League of Legends research ecosystem, not an individual repository.**

We need to reconstruct his development history, understand how his repositories interact, identify which components became obsolete and establish how much of his latest research we can reproduce.

## **1. His research ecosystem**

Based on the repositories we have inspected so far, his work can be divided into five generations.

| Generation                 | Repositories                                       | Objective                                                |
| -------------------------- | -------------------------------------------------- | -------------------------------------------------------- |
| 1 — Game simulation        | `LeagueSandbox-RL-Learning`, `pylol`, `lolgym`     | Allow AI agents to interact with a simulated League game |
| 2 — Reinforcement learning | `LoLRLE`                                           | Train competitive combat agents using PPO                |
| 3 — Replay extraction      | `tlol`, `tlol-py`, `tlol-scraper`, `tlol-explorer` | Extract game states and build training datasets          |
| 4 — Machine learning       | `tlol-ml`, `tlol-rl`, `tlol-llm`, `LeagueLLM`      | Explore different AI training approaches                 |
| 5 — Accelerated simulation | `brokenwings`, `riftgym`                           | High-speed simulation, parallel training and self-play   |

These generations are a preliminary conceptual classification, not yet a verified chronological history of every repository.

## **2. Complete inventory of his League repositories**

I checked his GitHub repository listing again and identified additional projects we previously overlooked, particularly `tlol-agent`.

| ID   | Repository                                                                                                          | Functionality                                           |
| ---- | ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| MS01 | [LeagueSandbox-RL-Learning](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning?utm_source=chatgpt.com) | Modified C# game server                                 |
| MS02 | [pylol](https://github.com/MiscellaneousStuff/pylol?utm_source=chatgpt.com)                                         | Python simulation interface                             |
| MS03 | [lolgym](https://github.com/MiscellaneousStuff/lolgym?utm_source=chatgpt.com)                                       | Reinforcement learning environments                     |
| MS04 | [pylol-demo](https://github.com/MiscellaneousStuff/pylol-demo?utm_source=chatgpt.com)                               | Executable demonstration notebook                       |
| MS05 | [LoLRLE](https://github.com/MiscellaneousStuff/LoLRLE?utm_source=chatgpt.com)                                       | Distributed PPO training                                |
| MS06 | [tlol](https://github.com/MiscellaneousStuff/tlol?utm_source=chatgpt.com)                                           | Historical replay datasets                              |
| MS07 | [tlol-py](https://github.com/MiscellaneousStuff/tlol-py?utm_source=chatgpt.com)                                     | Dataset transformation                                  |
| MS08 | [tlol-scraper](https://github.com/MiscellaneousStuff/tlol-scraper?utm_source=chatgpt.com)                           | Game-state extraction                                   |
| MS09 | [tlol-scraper-pandoras](https://github.com/MiscellaneousStuff/tlol-scraper-pandoras?utm_source=chatgpt.com)         | Alternative replay extraction                           |
| MS10 | [tlol-explorer](https://github.com/MiscellaneousStuff/tlol-explorer?utm_source=chatgpt.com)                         | Visual dataset management                               |
| MS11 | [tlol-analysis](https://github.com/MiscellaneousStuff/tlol-analysis?utm_source=chatgpt.com)                         | Dataset quality analysis                                |
| MS12 | [tlol-ml](https://github.com/MiscellaneousStuff/tlol-ml?utm_source=chatgpt.com)                                     | Behavioral cloning                                      |
| MS13 | [tlol-rl](https://github.com/MiscellaneousStuff/tlol-rl?utm_source=chatgpt.com)                                     | Reinforcement learning integration                      |
| MS14 | [tlol-llm](https://github.com/MiscellaneousStuff/tlol-llm?utm_source=chatgpt.com)                                   | LLM-based game analysis                                 |
| MS15 | [LeagueLLM](https://github.com/MiscellaneousStuff/LeagueLLM?utm_source=chatgpt.com)                                 | LLM research                                            |
| MS16 | [tlol-general](https://github.com/MiscellaneousStuff/tlol-general?utm_source=chatgpt.com)                           | Foundation and reasoning models                         |
| MS17 | [tlol-agent](https://github.com/MiscellaneousStuff/tlol-agent?utm_source=chatgpt.com)                               | Human-level AI from replay datasets                     |
| MS18 | [brokenwings](https://github.com/MiscellaneousStuff/brokenwings?utm_source=chatgpt.com)                             | Accelerated simulation engine; source unavailable to us |
| MS19 | [riftgym](https://github.com/MiscellaneousStuff/riftgym?utm_source=chatgpt.com)                                     | Modern parallel RL training                             |

## **3. How everything connects**

He has essentially pursued two different approaches:

**Reinforcement learning:** AI learns by playing millions of simulated games.

**Imitation learning:** AI learns from actual human gameplay recorded in replay datasets.

Combining both approaches could be particularly valuable for our project.

## **4. Important new discovery**

His `tlol-agent` repository references approximately **140,000 League of Legends replays** from another researcher, Maknee.

| Resource           | Link                                                                                                                                   |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| Replay dataset     | [Hugging Face](https://huggingface.co/datasets/maknee/league-of-legends-decoded-replay-packets?utm_source=chatgpt.com)                 |
| Season 12 dataset  | [Hugging Face](https://huggingface.co/datasets/maknee/league-of-legends-decoded-replay-packets-s12-unorganized?utm_source=chatgpt.com) |
| Processing library | [GitHub](https://github.com/Maknee/league-of-legends-decoded-replay-packets-gym/?utm_source=chatgpt.com)                               |

Additionally, his `tlol-ml` repository documents:

- 833 ranked Jinx games.
- 68.25 hours of gameplay.
- 1.18 million observation frames.
- Labeled player actions.
- 7.7 GB of training data.

This potentially means that **we can begin machine learning experiments without even having a working simulation engine yet**, subject to dataset availability, quality and usage rights.

## **5. Revised research timeline**

Before researching anything else, we should complete the following:

### **MiscellaneousStuff research sprint**

1/7 completed

**MS-R01 — Complete repository inventory**

Dec 8

**MS-R02 — Chronological development history**

Dec 8–9

**MS-R03 — Source code and dependency mapping**

Dec 9–10

**MS-R04 — Dataset and pretrained model inventory**

Dec 10–11

**MS-R05 — Research publications analysis**

Dec 11–12

**MS-R06 — Identify reusable components**

Dec 12–13

**MS-R07 — Select reproducible research baseline**

Dec 14

## **6. Our immediate direction**

For now, we should stop researching unrelated engines and focus entirely on understanding his work.

No new simulator development. No Angular dashboard. No unnecessary architectural decisions.

First, establish exactly what he built, what worked, what failed, and what remains accessible.

The repository inventory is now substantially more complete, but the source-level dependencies, actual training results and dataset availability still require verification. The next step is **MS-R02: reconstructing his complete development history**.