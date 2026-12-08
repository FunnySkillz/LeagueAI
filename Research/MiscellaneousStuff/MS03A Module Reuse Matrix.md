# MS-R03A — Module reuse matrix
Status: preliminary candidates from supplied source inspection; no component imported or validated locally.
Source: [MS-R03 attachment](../../docs/sources/MS_R03_SOURCE_ANALYSIS_2026-12-08.md). Module names without full paths must be located in a pinned upstream revision before reuse.

| Component | Supplied recommendation | Required work |
| --- | --- | --- |
| snapshot_pool.py | Reuse candidate | Integration and exact source/license verification |
| thread_vec_env.py | Reuse candidate | Performance validation |
| protocol.py | Reuse candidate | Compatible backend and message semantics |
| rewards.py | Adapt | Gameplay objectives, normalization and reward validation |
| encoding.py | Adapt | Additional champion mechanics |
| lol_gym.py | Adapt | Action-space requirements |
| session.py | Adapt | Synchronization and state freshness |
| multilane.py | Adapt | Alternative simulator compatibility |
| trainer.py | Adapt | Decouple simulator assumptions |
| Docker orchestration | Reuse candidate | Compatible accessible image and applicable terms |
| Legacy pylol | Fallback | Dependency modernization |

Recommendations are not unconditional approval to copy code. Pin revisions, preserve license notices, test behavior and record adaptation costs. MS-R06 remains pending and will synthesize this with history, datasets, publications and remaining source analysis.
