# MS-R07 next experiment plan

Prepared 2026-12-09. Status: researched and queued. Goal: decide whether the available Brokenwings bridge can support repeatable evaluation on a fixed timeline, and define the smallest fallback if it cannot.

## Evidence we have

The pinned image starts and completes headless episodes. In the previous matrix, the claimed idle opponent held its recorded position and both pairs matched at reset. All three idle scenarios diverged on the first step, including movement-only and attack-only trials with zero masked selections. The built-in opponent still varied at reset. Across 16 episodes, the observed first-step interval ranged from 267.524 to 287.943 ms of game time. [Matrix evidence](../Research/MiscellaneousStuff/MS07%20Architecture%20Decision.md#repeatability-matrix)

## Research findings and implications

- The pinned riftgym transport sends newline-delimited JSON and receives frames. In the single-lane path, reset waits for claimed champions to be alive and for a settle interval, and step sends actions then reads eight observations by default. The inspected paths contain no command sequence acknowledgement or API to advance the engine by exactly N ticks. The shared-session path also drains a configured number of frames. Switching to the shared session alone gives us no stronger timing guarantee. [Transport](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/env/protocol.py) · [Single lane](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/env/lol_env.py) · [Shared session](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/env/session.py)
- Gymnasium defines a seeded reset and a transition-returning step, with separate termination and truncation flags. In riftgym the seed initializes the Python generator, and the server reset request carries no seed. Identical action IDs can also decode differently when observations differ. The next experiment will send identical absolute command payloads from matched observations. [Gymnasium Env API](https://gymnasium.farama.org/api/env/) · [Pinned wrapper](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/env/lol_gym.py)
- The image labels source revision `090a38d5d5a08636f0c1f06dd5908ef96728912a`. An anonymous GitHub API request for that commit returned HTTP 404 on December 9. That limits access through the public endpoint. A different public fork can only stand in for the image build once source and protocol correspondence are established.
- The upstream author separately describes replacing wall-clock dependencies with step-provided time and, in later FastSim work, comparing engines from the same recorded state. Our pinned image and public riftgym path establish a runnable integration. Access to that later fixed-step implementation and its contract remains unverified. [Upstream 5v5 write-up](https://miscellaneousstuff.github.io/2026/11/13/superhuman-league-of-legends-part-4-brokenwings-5v5.html)

## Next execution chunk

Run on the existing GitHub Actions research branch. Keep the image, riftgym commit, dependencies, spawn and lane configuration from the matrix. Use the raw single-lane bridge so the experiment measures one command without the Gym wrapper's one-time ability setup or observation-dependent action decoding. Keep the player and opponent claimed.

| Task | Work | Evidence to save |
| --- | --- | --- |
| 1 | Freeze configuration and declare checks before running | Digests, versions, spawn, target, timeouts, trial counts |
| 2 | Implement a trace probe with bounded reads | Reset and per-frame game ticks, host monotonic timestamps, positions, action payload and JSONL output |
| 3 | Establish a no-command control | Matching reset, stationary player and opponent, increasing game ticks |
| 4 | Send one fixed move from the player spawn (6700, 6700) to (6910, 6910) | Identical canonical payload and first observed displacement along the move direction |
| 5 | Run ten moves on one reused server, resetting between trials | Within-process first-motion and position variation |
| 6 | Run ten moves on fresh containers, one per container | Between-process first-motion and position variation |
| 7 | Compare existing eight-frame sampling with alignment by game time at 100, 200 and 300 ms after the first observed motion | Position spread at comparable horizons and the sampling error of each frame |
| 8 | Check cleanup and save failures as evidence | Container counts, missed motion, reset mismatches, timeout and missing-field counts |
| 9 | Re-run any apparent pass independently with the same pins | Independent trace comparison and outcome |
| 10 | Record the result and foundation recommendation | Linked run, raw trace evidence, measured effects and an explicit proceed, restrict or switch recommendation |

Use per-trial bounded waits and a job timeout. Spread fresh-container trials across jobs if required. Calculate the difference from the matched spawn at full recorded precision and require at least one world unit of movement for first-motion detection. Report the last stationary and first moving frames as an observed interval. Host send time and game ticks are separate clock domains. Buffered observations may arrive after the host sends the command. Do not infer the command's application tick from those timestamps. Compare the first frame at or after each horizon and report its overshoot. This is diagnostic alignment and cannot make the engine deterministic.

## Decision and follow-through

| Result | Decision |
| --- | --- |
| Repeatability holds in two independent batches and the matching horizon can be tied to a verified server boundary | Test short movement, attack and ability sequences with a fixed action stream, then add a rejection test for stale observations. Consider the bridge for an exact-replay baseline only after those sequences reproduce. |
| Alignment reduces spread but the bridge exposes no verified command boundary | Keep Brokenwings as the integration reference. Evaluate its usefulness for statistical training separately with held-out seeds, independent opponents and repeat runs. Reserve exact replay for a controllable backend. |
| Matched initial states and identical commands still show meaningful divergence, or the experiment cannot establish a boundary with the available artifact | Close this pin as unverified for exact replay. Run a small original offline environment spike with explicit `reset(seed, scenario)` and `step(commands, ticks)` operations, a local clock, seeded randomness and a state hash. Start with two generic entities, movement, collision and termination. Verify identical traces across resets and fresh processes before adding combat, agents or optimization. |

For the first experiment, any difference in a reset snapshot or boundary-aligned state hash is an exact-match failure. Report coordinate spread as a continuous measure, including matched time and frame overshoot. Choose any approximate tolerance only after defining the evaluation task that would use it. A working smoke test is the baseline for integration. It provides no policy-quality or training-throughput result.

Publish the probe and CI configuration on the research branch in small commits. Record verified results, remaining uncertainties and the proposed decision on main in a separate chunk. The user can review the evidence before an engine choice.
