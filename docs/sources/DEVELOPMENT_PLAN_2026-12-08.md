# **LeagueAI — Research & Development Plan**

**Project start:** December 8, 2026\
**Target MVP:** March 1, 2027\
**Development period:** 12 weeks\
**Estimated commitment:** 8–12 hours per week\
**Purpose:** Non-commercial AI research\
**Development approach:** Maximum reuse of existing open-source software, assisted by Codex.

Our first major objective is a functioning, reproducible simulation environment in which we can train and evaluate our own reinforcement learning agents.

## **1. Project timeline**

## **12-week development roadmap**

December 2026 – March 2027Estimated schedule, subject to simulator availability and technical validation.

| Milestone         | Deadline | Deliverable                                      |
| ----------------- | -------- | ------------------------------------------------ |
| M0 — Research     | Dec 14   | Verified dependencies and architecture decision  |
| M1 — Reproduction | Dec 28   | Existing simulation and baseline agent running   |
| M2 — Integration  | Jan 11   | Our own controllable simulation environment      |
| M3 — Champions    | Jan 25   | First two champions with tested combat mechanics |
| M4 — AI training  | Feb 8    | First independently trained agent                |
| M5 — Self-play    | Feb 22   | AI agents improving through competition          |
| M6 — MVP          | Mar 1    | Reproducible research results and documentation  |

Full 5v5 gameplay is a subsequent research objective, not a realistic requirement for the initial 12-week MVP.

## **2. Obsidian Zettelkasten vault**

I've created a complete Obsidian-compatible vault containing **17 interconnected Markdown notes**.

**LeagueAI — Research Vault**

17 Markdown notes · Roadmap · Research · Codex instructions

Download Obsidian Vault

Direct ZIP download⁠

The structure is:

```
LeagueAI-Vault/
├── 00 Start Here.md
├── 01 Roadmap.md
├── 02 Research Index.md
├── 03 Architecture Decision.md
├── 04 Codex Assignment.md
├── 05 Experiment Template.md
├── 06 Risk Register.md
├── 07 Weekly Review.md
└── Research/
    ├── R01 riftgym.md
    ├── R02 LeagueSandbox RL.md
    ├── R03 pylol and lolgym.md
    ├── R04 Brokenwings.md
    ├── R05 Historical datasets.md
    ├── R06 Legacy PPO.md
    ├── R07 Research series.md
    ├── R08 Alternative engines.md
    └── R09 Data and policy.md
```

Every research note contains source links, findings, outstanding verification tasks and internal Obsidian links.

## **3. Research index**

These are our primary knowledge references. We can use their short IDs throughout the project instead of repeatedly including long URLs.

| ID  | Source                                                                                                                                             | Purpose                       |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| R01 | [riftgym](https://github.com/MiscellaneousStuff/riftgym?utm_source=chatgpt.com)                                                                    | Modern RL infrastructure      |
| R02 | [LeagueSandbox RL](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning?utm_source=chatgpt.com)                                         | Existing C# game server       |
| R03 | [pylol](https://github.com/MiscellaneousStuff/pylol?utm_source=chatgpt.com)                                                                        | Simulation interface          |
| R04 | [Brokenwings](https://github.com/MiscellaneousStuff/brokenwings?utm_source=chatgpt.com)                                                            | Alternative simulation engine |
| R05 | [TLoL](https://github.com/MiscellaneousStuff/tlol?utm_source=chatgpt.com)                                                                          | Historical training datasets  |
| R06 | [LoLRLE](https://github.com/MiscellaneousStuff/LoLRLE?utm_source=chatgpt.com)                                                                      | Existing PPO implementation   |
| R07 | [Latest research](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html?utm_source=chatgpt.com) | Advanced 5v5 research         |
| R08 | [LeagueSandbox](https://github.com/LeagueSandbox/GameServer?utm_source=chatgpt.com)                                                                | Alternative engine ecosystem  |
| R09 | [Data Dragon](https://developer.riotgames.com/docs/lol?utm_source=chatgpt.com)                                                                     | Champion and item data        |

I also discovered additional candidate engines, including Chronobreak, LoLServer and other Brokenwings repositories. These are documented under R04 and R08, although their suitability and licensing still require verification.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.gitgud.io\&sz=32)

GitLab+2



## **4. How we organize our research**

We distinguish four types of knowledge:

| Type       | Meaning                                       |
| ---------- | --------------------------------------------- |
| Documented | Confirmed from source code or documentation   |
| Reported   | Results claimed by another researcher         |
| Reproduced | Results we independently verified             |
| Proposed   | Our ideas requiring implementation or testing |

For example, his reported 77% AI win rate is not something we mark as reproduced until we successfully execute the experiment ourselves.

This distinction is important if we want to conduct proper research rather than simply develop software.

## **5. What you do now**

1. Extract the ZIP into your Obsidian workspace.
2. Open `00 Start Here.md`.
3. Create the `LeagueAI` GitHub repository.
4. Copy the vault alongside the repository so Codex can access the notes.
5. Paste `04 Codex Assignment.md` into Codex.

The Codex assignment is deliberately limited to the first sprint. We will evaluate the results before authorizing further development.

**Outstanding blockers:** The simulator builds, Docker image availability and trained checkpoints have not yet been independently verified. The 12-week timeline and weekly commitment are planning assumptions I selected, and we should revise them after our first successful simulation run.