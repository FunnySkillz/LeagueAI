# MS-R04 — Datasets, models and checkpoints
Research date: 2026-12-08. Status: **Inventory completed; runtime verification pending.**
Source: [supplied MS-R04 research](../../docs/sources/MS_R04_DATASETS_2026-12-08.md). All sizes, licenses, capabilities and availability descriptions below are supplied findings, not independently verified downloads or executions in this update.

## Dataset inventory
| ID | Dataset | Supplied quantity | Patch | Priority |
| --- | --- | --- | --- | --- |
| DS01 | EarlyFF | 191 games | 11.21 | Low |
| DS02 | Miss Fortune | 2,488 games | 11.21 | Medium |
| DS03 | Jinx ML | 833 games | 12.2 | High |
| DS04 | Ezreal pilot | Approximately 10,000 games | 13.23 | High |
| DS05 | Ezreal extended research | 60,000-game target; downloadable total unverified | 13.23 | Medium |
| DS06 | Maknee organized replays | 700,000+ reported games | Multiple | Critical |
| DS07 | Maknee unorganized replays | Unverified quantity | Season 12 | Low |
| DS08 | Worlds 2022 final | 1 game | 12.18 | Medium |

Historical smaller counts in earlier notes remain historical reports. The newer Maknee total is a publisher-reported collection size, not a local count.

## DS03 — Jinx behavioral cloning
The supplied research describes 1,189,786 encoded observation/action frames, 68.25 gameplay hours, an 889 MB download and 7.7 GB extracted data. Of 1,395 original games, 833 reportedly converted successfully; investigate conversion failures and selection bias.
Sources: [TLoL dataset information](https://github.com/MiscellaneousStuff/tlol#jinx-dataset-patch-122), [tlol-ml implementation](https://github.com/MiscellaneousStuff/tlol-ml).
Potential supervised-learning reproduction does not require an interactive simulator. Availability, schema, quality and licensing still require verification.

## Model inventory
| ID | Model | Supplied availability |
| --- | --- | --- |
| MD01 | riftgym MaskablePPO | Download unverified |
| MD02 | league5 v40000 | Research results published; artifact access not established |
| MD03 | league6 v64400 | Research results published; artifact access not established |
| MD04 | 5v5 v046575 | Public browser demonstration reported |
| MD05 | OpenLeague5 | Example implementation reported; exact artifact/source location to verify |

The [November 13 demonstration](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html) is a lead for MD04. Standalone weights, source access, runtime compatibility and reuse permissions remain unverified.

## Public interface versus later research
| Property | Public riftgym, supplied description | Latest 5v5 research, supplied description |
| --- | --- | --- |
| Observation features | 110 | 2,914 |
| Champions in scenario | 2 | 10 |
| Decisions per second | Approximately 3.75 | 7.5 |
| Minion awareness | Limited | Yes |
| Jungle awareness | No | Yes |
| Structures | No | Yes |
| Fog of war | Not established | Yes |

Do not assume the public package can load the later policy or reproduce the reported engine. Validate schema, timing, normalization, recurrence, action encoding and simulator version before combining artifacts.

## Next steps and limits
See [Maknee dataset note](MS04A%20Maknee%20Replay%20Dataset.md) and [experiment queue](MS04B%20Experiment%20Queue.md).
No dataset or model was downloaded or executed here. MS-R03 remains partial. MS-R05 publication analysis is next; MS-R06 reuse assessment and MS-R07 foundation selection remain pending.
