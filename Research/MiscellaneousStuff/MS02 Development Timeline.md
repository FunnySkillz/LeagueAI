# MS-R02 — Development timeline
Research date: 2026-12-08. Status: historical timeline established in supplied research.
Provenance: [original MS-R02 attachment](../../docs/sources/MS_R02_HISTORY_2026-12-08.md). This note imports the findings; no independent chronology audit, simulator execution or benchmark was performed here. Exact first/last commit dates remain unverified.

## Reported chronological milestones
| Period | Work | Reported achievement | Limitation / transition |
| --- | --- | --- | --- |
| 2019 | OpenAI Five inspiration | Research motivation | Context, not a repository start date |
| 2020 | PyLoL / LeagueSandbox / Redis, adapted PySC2 architecture | Functional RL environment | Simulator engineering and perceived compute limitations |
| 2021 | TLoL replay approach | Structured gameplay datasets | Extraction reliability |
| 2022 | Behavioral cloning | Labeled Jinx dataset | Limited gameplay coverage |
| 2023 | TLoL patch 13.23 | Millions of Ezreal observations | Updates disrupting extraction, incomplete observations/action labels |
| 2025 | Voyager-inspired LLM agents | Policy-generation experiments | Still depended on a suitable environment |
| April 2026 | Brokenwings 1v1 | PPO against scripted opponents | Simplified legacy mechanics |
| September 2026 | FastSim | High-throughput simulation work | Fidelity and mechanics coverage |
| November 2026 | Brokenwings 5v5 | Large-scale self-play and improvement | Limited modern-patch coverage |

These are research milestones, not confirmed work start/stop dates or locally reproduced achievements.

## Transition explanations and sources
The supplied research attributes early PyLoL abandonment to simulator engineering demands and perceived compute limits, then a move to imitation learning from human gameplay. Later LLM experiments still faced environment limitations. Faster reference-validated simulation became the focus in 2026.
See the author's [November 3 retrospective](https://miscellaneousstuff.github.io/2026/11/03/superhuman-league-of-legends-part-2-brokenwings.html), including its PyLoL and Voyager discussions, and [TLoL repository](https://github.com/MiscellaneousStuff/tlol).
Keep author-stated explanations separate from our interpretation. Do not equate inactivity with failure or assert every track replaced the previous one.

## Dataset milestones reported in the attachment
| Dataset | Patch | Reported size |
| --- | --- | --- |
| Early surrender games | 11.21 | 191 games |
| Miss Fortune | 11.21 | 2,488 games |
| Jinx | 12.2 | 1.18 million frames |
| Ezreal | 13.23 | Approximately 5.4 million frames |

Availability, quality and usage rights are MS-R04 work; these counts do not establish usable training examples.

## Advanced reported results
The supplied research attributes these to the [November 13 5v5 publication](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html):
- Single-core simulation relative to real time on GH200 hardware: C# server 24×, Python/Numba 144×, Rust FastSim 566×.
- Approximately 1.2 million agent steps/second, 128 billion total agent steps and 49.8 training hours.
- Best checkpoint 2,966 internal experimental Elo, which is not comparable to the ranked League ladder.

These are reported measurements with different metrics/workloads; do not combine them into a local performance claim. The attachment also identifies an in-browser WASM simulator/policy demonstration on that article. Its operation, source availability, artifact provenance and reuse rights remain to be checked in MS-R04.

## Lessons proposed for LeagueAI
Use a working reference, validate correctness, then optimize measured bottlenecks. Separate training simulation from rendering/network overhead. Test reward incentives and actual gameplay performance; retain independent scripted benchmarks alongside self-play ratings. Reuse appropriately authorized datasets rather than assuming a new extraction pipeline is needed. Choose technology based on evidence rather than familiarity.

## Remaining history gaps
Exact revision dates, source-level transition evidence, publicly accessible implementations/checkpoints and direct traceability of every result remain open. Later MS-R03–MS-R06 findings should refine this timeline. MS-R02 is complete at the supplied historical-summary level, not a complete per-repository audit.
