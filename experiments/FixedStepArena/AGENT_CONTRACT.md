# Proposed v0 agent contract

The first adapter exposes the original corridor arena to one policy at a time. It exercises reset, observation, action and episode boundaries without requiring a network service or a training library. The adapter is proposed. The current arena verification runs directly against the C# core.

| Operation | Contract |
| --- | --- |
| Reset | Accept an explicit unsigned 32-bit seed and a scenario with width and tick limit. Reset the arena and wrapper counters, then return the initial observation and metadata. The baseline uses width 16 and limit 8. |
| Observation | Three integers in order: player cell, opponent cell, ticks remaining. For one configured scenario the first two are in `[0, width - 1]` and the last is in `[0, tick limit]`. The adapter uses the same side and field order each time. |
| Player action | One discrete ID. `0` holds, `1` moves left, and `2` moves right. Reject invalid IDs before changing state. Wall and occupancy constraints are resolved by the arena. |
| Opponent | Use a fixed hold policy for the compatibility baseline. A future adapter can inject a deterministic scripted policy behind the same interface. |
| Step | Map the action to the paired arena command and advance by one tick. Return the resulting observation, reward and episode flags. Calls after the episode boundary require reset. |
| Reward | Return 0.0 for the compatibility baseline. A later learning task needs its own objective and evaluation opponent. |
| Episode boundary | The current corridor has no task-defined terminal outcome. The adapter reports `terminated=false`, with `truncated=true` when its configured time limit is reached. The core's `Ended` flag guards further steps. |
| Metadata | Include the effective seed, tick and versioned state hash for reset and step. Metadata stays outside the policy observation. |

This follows the [Gymnasium reset and step conventions](https://gymnasium.farama.org/api/env/). A future Gymnasium wrapper can expose the observation as an integer Box and the action as Discrete(3). Bind the scenario at wrapper construction so the space bounds stay fixed. A seeded reset should initialize the wrapper's RNG through Gymnasium as well as forwarding the effective seed to the core.

## Acceptance before an agent run

1. Run a scripted hold and movement sequence through the adapter. Returned observations and hashes must match the C# core after reset and every individual tick.
2. Verify scenario bounds, action ID mapping, rejection without mutation, and the difference between task termination and a time limit.
3. Check two interleaved environment instances for state isolation and reproduce an episode after reset.
4. When a Python wrapper is added, run Gymnasium's environment checker and a short scripted rollout before introducing policy training or changing the arena mechanics.

Brokenwings remains the League-like integration reference. This contract tests the replay and adapter boundaries for the original prototype. [Replay spike](README.md)
