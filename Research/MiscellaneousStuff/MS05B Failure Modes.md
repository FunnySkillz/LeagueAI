# MS05B — Failure modes

Status: extracted from supplied publication analysis; prevention requirements are proposed.

| Failure | Risk | Preventive test |
| --- | --- | --- |
| Terminal structure cannot die | Endless episodes | Structure lifecycle and full-game termination tests |
| Minions accumulate or stop waves | Lane progression collapses | Wave/pathfinding stress tests |
| Entity slots exhaust | Spawns silently stop | Capacity and reclamation tests |
| Buff storage exhausts | Abilities stop applying effects | Buff lifecycle and long-run tests |
| Observation is stale | Wrong action/outcome learning | State freshness and ordering tests |
| Reward pays proxy objectives | Farming or idling dominates | Reward audit and independent opponents |
| Self-play rating hides draws | Misleading improvement | Completion and draw-rate metrics |
| Reference and optimized engines share a bug | Differential test passes invalid behavior | Independent invariants and complete-game checks |
