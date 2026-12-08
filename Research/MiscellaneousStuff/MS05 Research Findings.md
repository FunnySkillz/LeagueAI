# MS-R05 — Publication analysis
Status: complete at supplied publication-analysis level; local reproduction remains outstanding.
Analyze dated publications alongside repository history. Extract objectives, methods, architecture changes, training conditions, results, limitations and author-stated motivations.
Link each finding to its publication and relevant revision. Label external results Reported until locally reproduced.
Start with the November series indexed in [existing research](../../docs/RESEARCH.md); do not assume publications expose all implementation details or make private components available.
Distinguish direct author explanations, our inference and unknowns, especially when explaining changed approaches.

## Imported technical findings

Source: [supplied MS-R05 research](../../docs/sources/MS_R05_PUBLICATIONS_2026-12-08.md). The four November articles describe a reference C# engine, Python/Numba FastSim and an optimized Rust simulator. The key method is differential testing: identical actions and states are compared until the first divergent state and tick.

The supplied advanced 5v5 model is reported as a shared recurrent policy with 8.07M parameters, a 512-unit LSTM, 2,914 input features and 7.5 decisions per second. Its factorized action heads reportedly use horizontal movement (9), vertical movement (9), ability/aim (38) and target (55), with action masks. Reported PPO reference settings include Adam, learning rate 0.00015, clip 0.2, gamma 0.999, GAE 0.95, entropy coefficient 0.01, value coefficient 0.5, gradient clip 0.5, 4,096 games, 10 agents, 64 decisions per rollout, 2,621,440 steps per rollout, 40 minibatches, one PPO epoch, and 80/20 current/historical opponents. These are scale references, not LeagueAI defaults.

The supplied analysis reports four defects that invalidated 5v5 training: an invulnerable nexus, minion accumulation at inhibitors, exhausted minion capacity, and exhausted buff allocation. It also reports modern behavioral cloning declining from 70% after 900 games to 44% after 15,881 games after observation corrections. These motivate lifecycle/stress tests, reward audits and independent gameplay evaluation.

## LeagueAI principles extracted

EP01 reuse before rewrite; EP02 correctness before optimization; EP03 reproducible experiments; EP04 observation consistency; EP05 independent opponents; EP06 complete-game testing; EP07 measure opponent selection; EP08 detect reward exploitation; EP09 separate simulator/training throughput; EP10 do not equate internal Elo with ranked performance.

See [training blueprint](MS05A%20Training%20Blueprint.md), [failure modes](MS05B%20Failure%20Modes.md), and [reproduction gates](MS05C%20Reproduction%20Gates.md). MS-R06 reusable-component analysis is next.

A limited site/documentation check is recorded in [research-site guide](../../docs/MS_DOCUMENTATION_APPROACH.md), including 2021, 2023, 2025 and 2026 article links. This is source indexing and documentation-style review only; Full MS-R05 analysis remains outstanding and is now next.

MS-R04 identifies the next analysis scope: neural network architecture, training parameters, reward functions, simulation optimizations and unsuccessful experiments. Distinguish the public riftgym implementation from later 5v5 research; a browser demonstration does not establish standalone model availability.
