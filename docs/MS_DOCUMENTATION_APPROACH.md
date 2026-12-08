# Research site and progress documentation

Checked 2026-12-08. The working site is [miscellaneousstuff.github.io](https://miscellaneousstuff.github.io/), rather than the incomplete miscellaneousstuff.github address.

## Reading index

The site organizes dated articles into linked series. These are publication dates, not verified project start or stop dates.

| Date | Research article | Use in our research |
| --- | --- | --- |
| 2021-09-01 | [TLoL Part 1 — Existing Solutions](https://miscellaneousstuff.github.io/project/2021/09/01/tlol-part-1-existing-solutions.html) | Early framing and prior work |
| 2023-12-23 | [TLoL Part 7 — Dataset Acquisition, Transformation and Model Training](https://miscellaneousstuff.github.io/project/2023/12/23/tlol-part-7-dataset-transformation.html) | Dataset pipeline and model experiments |
| 2025-11-28 | [TLoL — Deep Learning / Grok](https://miscellaneousstuff.github.io/project/2025/11/28/lol.html) | Later research framing |
| 2026-11-02 | [Superhuman League Part 1 — Background](https://miscellaneousstuff.github.io/2026/11/02/superhuman-league-of-legends-part-1-background.html) | RL, imitation learning and renewed project context |
| 2026-11-03 | [Part 2 — Brokenwings 1v1](https://miscellaneousstuff.github.io/2026/11/03/superhuman-league-of-legends-part-2-brokenwings.html) | Accelerated simulation reading lead |
| 2026-11-04 | [Part 3 — Patch 26.19 1v1](https://miscellaneousstuff.github.io/2026/11/04/superhuman-league-of-legends-part-3-live.html) | Modern-patch simulation reading lead |
| 2026-11-13 | [Part 4 — Brokenwings 5v5](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html) | Detailed experiment and progress reporting |

The homepage also lists TLoL Parts 2–6. Expand the bibliography during MS-R05. This check covered the site index and selected articles; it is not completion of MS-R02 or MS-R05. The RSS link was present, but its feed could not be retrieved by the browsing tool.

## Observed documentation practices

The 2023 [Part 7](https://miscellaneousstuff.github.io/project/2023/12/23/tlol-part-7-dataset-transformation.html) separates acquisition, filtering, scraping, transformation and model exploration. Its dataset criteria table states both choices and reasons, and the article links back to earlier installments.

The 2026 [Part 4](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html) gives a dated sequence of work, explains bottlenecks and changes, reports unsuccessful attempts, and compares outcomes. Appendices expose observation/action design, rewards, model architecture, evaluation limitations and a training log. It explains a return to the older engine as an experiment to test full-game scaling and learning; the article attributes the later Rust port to profiling and compilation costs. These are author-reported explanations, not our reproduced findings.

## LeagueAI practice to adopt

Use the [progress entry template](PROGRESS_ENTRY_TEMPLATE.md) for experiments and significant decisions. Keep a short outcome/status in docs/PROGRESS.md and link a detailed note when needed. Record the question, context, dated attempts, observed failures, measured evidence, reason for the next change, limitations and next experiment.

Add exact commands, revisions, seeds, hardware and artifact paths when we execute experiments. Distinguish upstream claims, author-stated motivations, our inferences and reproduced results. Link back to previous entries so changes of direction remain understandable. Never treat a reported metric as a result on our hardware.

This is a documentation convention, not authorization to begin the pending research sprint or implement a simulator.
