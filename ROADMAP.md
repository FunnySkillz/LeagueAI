# LeagueAI roadmap
Status: documentation initialized; Phase 0 not started.

- [x] Establish project brief, contributor instructions, capability guide and tracking documents.
- [ ] Phase 0 — Research and feasibility: inspect all listed repositories and relevant upstreams; compare extending LeagueSandbox-RL-Learning, integrating riftgym, and a lightweight C# engine. Gate: evidence-backed foundation decision, license constraints and reproduction plan.
- [ ] Phase 1 — Reproduce existing results: run an available scripted/trained agent in reproducible 1v1; measure throughput, CPU and memory. Gate: actual execution logs and setup instructions, or explicit blockers.
- [ ] Phase 2 — Combat simulation: attributes, movement, collision, resources, damage/resistance, attack timing, attacks/spells, cooldowns, projectiles, effects, crowd control, death/respawn and deterministic resets. Gate: regression-tested core mechanics.
- [ ] Phase 3 — Champions: implement Jax and Renekton on one documented modern patch. Gate: sourced ability specifications and tests for every ability.
- [ ] Phase 4 — RL integration: observations, actions/masks, termination, rewards, seeded resets, random/scripted agents, PPO, checkpoints and baseline evaluation. Gate: reproducible training and evaluation.
- [ ] Phase 5 — Self-play: historical/diverse opponents, randomized starts, separated evaluation, win rates and Elo. Gate: checks for leakage and simulator exploits.
- [ ] Phase 6 — Performance: benchmark ticks/steps, concurrency, CPU/memory and training throughput; optimize measured bottlenecks.
- [ ] Phase 7 — Gameplay expansion: minions, last-hitting, economy, leveling, items, runes, turrets, recall/shop, waves, vision, jungle, objectives and multi-agent play.
- [ ] Phase 8 — Visualization: Angular playback, matchup configuration, training/metrics, comparison, event timelines, movement and checkpoint management. Gate: working simulation and training pipeline first.

Detailed requirements remain in docs/PROJECT_BRIEF.md. Track active work in docs/TASKS.md.
