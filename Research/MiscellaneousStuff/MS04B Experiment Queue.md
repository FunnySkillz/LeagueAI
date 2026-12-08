# MS04B — Experiment queue
Status: proposed experiments from supplied MS-R04 research; **none executed or scheduled**.
Source: [MS-R04 attachment](../../docs/sources/MS_R04_DATASETS_2026-12-08.md).

| ID | Experiment | Dependency | Evidence required for completion |
| --- | --- | --- | --- |
| E01 | Parse a first recorded match | Maknee sample | Exact revision/file, permitted use, parsing command, schema and success/error report |
| E02 | Reconstruct movement and actions | Replay Gym | Timestamped reconstruction checked against sample events |
| E03 | Train next-action prediction | PyTorch and labeled data | Match-separated splits, configuration, seed, baseline and evaluation |
| E04 | Reproduce Jinx behavioral cloning | TLoL-ML and Jinx dataset | Verified schema/license, runnable setup and comparable metrics |
| E05 | Train PPO combat agent | Brokenwings + riftgym | Compatible backend, reset/step validation, checkpoint and independent evaluation |
| E06 | Compare imitation learning and RL | Both pipelines | Comparable task, observations/actions, evaluation protocol and limitations |

Historical-data research can progress independently of simulator availability when assigned. Prediction accuracy and replay reconstruction do not establish interactive gameplay skill. Respect dependencies; do not infer an execution order or run authorization from this queue.

Current next research task: MS-R05, systematic analysis of neural architectures, training parameters, rewards, simulation optimization and failed experiments. Use [progress template](../../docs/PROGRESS_ENTRY_TEMPLATE.md) when experiments are authorized.
