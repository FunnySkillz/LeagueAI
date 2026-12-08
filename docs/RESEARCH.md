# Preliminary research and remaining verification

> Current direction (2026-12-08): MS-R01 supplied inventory of 19 repositories is complete. MS-R02 historical summary is complete as supplied, MS-R03 source analysis is partial, and MS-R04 inventory is complete with runtime verification pending; MS-R05 is next; MS-R06–MS-R07 remain pending. Research execution and implementation are not authorized by this documentation update. The previous R04 + R01 / alternative-engine execution order is deferred. See the [MS research index](../Research/MiscellaneousStuff/MS00%20Research%20Index.md).
Preliminary research supplied by the user is incorporated. Technical foundation selection remains open.
The original supplied findings and revised implementation proposal are preserved in [research source](sources/PRELIMINARY_RESEARCH_2026-12-08.md). They report inspection of upstream READMEs/licenses on 2026-12-08; this documentation update does not independently repeat those inspections.

## Evidence labels
- Documented: verified by inspecting source or documentation; record who inspected what revision.
- Reported: external results or assertions not independently reproduced here.
- Reproduced: executed and verified locally with evidence.
- Proposed: an idea or implementation direction awaiting validation.

No simulator build, agent run, test suite or benchmark has been reproduced in this repository yet.

## Supplied findings
License/version/capability entries below are imported findings pending exact-revision verification before reuse.

| ID | Sources | Supplied findings | Intended investigation |
| --- | --- | --- | --- |
| R01 | [riftgym](https://github.com/MiscellaneousStuff/riftgym) | MIT; Python 3.11+, Gymnasium/SB3, masking, parallelism, checkpoints, experimental self-play and Docker orchestration | Inspect engine-independent modules and dependency compatibility |
| R02 | [LeagueSandbox RL](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning) | AGPL-3.0; C#/.NET Core 3.0; patch 4.20 | Build/run and measure modernization effort; no direct incorporation without explicit license decision |
| R03 | [pylol](https://github.com/MiscellaneousStuff/pylol), [lolgym](https://github.com/MiscellaneousStuff/lolgym) | MIT; legacy LeagueSandbox interface / Gym integration | Verify actual simulator and Python compatibility |
| R04 | [Brokenwings](https://github.com/MiscellaneousStuff/brokenwings) | Source reportedly returned 404; image referenced as ghcr.io/miscellaneousstuff/brokenwings:release | Verify source/image access, terms, checkpoints and executability |
| R05 | [tlol](https://github.com/MiscellaneousStuff/tlol), [tlol-py](https://github.com/MiscellaneousStuff/tlol-py) | Historical datasets; tlol-py reported MIT and patch 13.23 | Verify data/model availability, provenance and separate usage rights |
| R06 | [LoLRLE](https://github.com/MiscellaneousStuff/LoLRLE) | MIT; historical distributed PPO | Assess reusable ideas/code and obsolete dependencies |
| R07 | November research series below | Accelerated simulation, 1v1, modern patch and 5v5 research | Extract technical findings and distinguish reported results |
| R08 | [LeagueSandbox ecosystem](https://github.com/LeagueSandbox/GameServer) and other public engines/forks | Chronobreak, LoLServer and alternative Brokenwings repositories named in supplied plan without exact links | Discovery complete in supplied R08 update; candidate suitability and licenses still require validation |
| R09 | [Riot documentation / Data Dragon](https://developer.riotgames.com/docs/lol) | Proposed versioned champion/item data source; incomplete runtime mechanics specification | Verify mechanics sources, patch accuracy and permitted usage |

## R01 reported details
The supplied research describes 13 actions, 110 observation features, eight-direction movement, attacks/abilities, mana/cooldown masks, seeded resets, TensorBoard, MaskablePPO and historical opponent sampling. Do not assume these exact spaces fit Jax and Renekton.
Approximately 77% wins over 100 episodes against an engine behavior-tree opponent is an upstream result reported in the supplied research, not a locally reproduced result.

## R07 publications supplied
- [Part 1 — Background, 2026-11-02](https://miscellaneousstuff.github.io/2026/11/02/superhuman-league-of-legends-part-1-background.html)
- [Part 2 — Brokenwings 1v1, 2026-11-03](https://miscellaneousstuff.github.io/2026/11/03/superhuman-league-of-legends-part-2-brokenwings.html)
- [Part 3 — Modern patch, 2026-11-04](https://miscellaneousstuff.github.io/2026/11/04/superhuman-league-of-legends-part-3-live.html)
- [Part 4 — Brokenwings 5v5, 2026-11-13](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html)

## Next investigation and decision
R08 candidate discovery is complete; technical validation remains outstanding. [Candidate register and shortlist](R08_ALTERNATIVE_ENGINES.md) contains all 14 supplied leads. R04 + R01 validation is deferred behind MS-R02–MS-R06. Compare publicly available alternatives before committing to an engine. The earlier recommendation for an independent C# implementation is one candidate, superseded as a final decision by the user's latest direction.
Unknowns include exact upstream revisions, current activity, source quality, build compatibility, model access, image rights/access, mechanics coverage, integration cost and performance on our hardware.

For each candidate record URL, retrieval date, commit, license-file reference, architecture, dependencies, supported patch, mechanics, claimed versus verified behavior, run commands/results, reuse/rewrite candidates and blockers. See [task board](TASKS.md) and [architecture](ARCHITECTURE.md).

Latest research imports: [MS-R02 development timeline](../Research/MiscellaneousStuff/MS02%20Development%20Timeline.md), [MS-R03 dependency analysis](../Research/MiscellaneousStuff/MS03%20Dependency%20Graph.md) and [module reuse matrix](../Research/MiscellaneousStuff/MS03A%20Module%20Reuse%20Matrix.md). Results and suspected issues are supplied findings, not locally reproduced outcomes.

MS-R04 source is preserved in [original attachment](sources/MS_R04_DATASETS_2026-12-08.md). See the [vault inventory](../Research/MiscellaneousStuff/MS04%20Datasets%20and%20Models.md) for updated replay counts, models, checkpoint limitations and interface differences; reported quantities are not local measurements.

MS-R05 source is preserved in [original attachment](sources/MS_R05_PUBLICATIONS_2026-12-08.md). See the [publication analysis](../Research/MiscellaneousStuff/MS05%20Research%20Findings.md), training blueprint, failure modes and reproduction gates. Reported metrics remain external until locally reproduced.
