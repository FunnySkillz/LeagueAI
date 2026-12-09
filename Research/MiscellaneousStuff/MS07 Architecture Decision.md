# MS-R07 — Technical foundation and reproducible baseline

Preflight completed 2026-12-08. Recommend Brokenwings + riftgym as the first offline 1v1 reproduction target. Foundation selection remains open pending execution evidence and joint review.

| Candidate | Assessment |
| --- | --- |
| Brokenwings + riftgym | Public container metadata and a pinned MIT Python interface are available. The upstream headless duel and scripted Ezreal opponent provide a concrete smoke test. This is a legacy-patch baseline. |
| LeagueSandbox RL + PyLoL | Legacy fallback. A Redis bridge and older .NET toolchain add setup work. Server licensing, submodules and content provenance need review. |
| Original minimal offline environment | Fallback if upstream bring-up fails. Offers control over determinism and the interface, with implementation and validation effort. See [reuse assessment](MS06%20Reusable%20Components.md). |

## Observed evidence

- Anonymous GHCR manifest lookup for `ghcr.io/miscellaneousstuff/brokenwings:release` returned HTTP 200. OCI index digest is `sha256:d526532b55ca879387290c1b47a4f5ea67f06ac782c03d5911e4d104a4ab4caf`. Linux amd64 digest is `sha256:46d84e0af56a8cf736f9f9eaf0a67ec0782db26daa58a5027cc80d193471a0fc` and Linux arm64 digest is `sha256:7bc3707a108a449f3ff8565e64a34528a7eef0839c6e2fa3ab160d0a1bca8c36`.
- The amd64 image configuration names `MiscellaneousStuff/brokenwings` and revision `090a38d5d5a08636f0c1f06dd5908ef96728912a`. Source correspondence, image terms and layer pull remain unverified.
- The pinned riftgym tree at `d583a5dfb7109db936466c2c596e6cd7f954cec2` had 72 entries and no ZIP, PT, PTH, ONNX or safetensors files. GitHub's releases endpoint returned an empty list. The quickstart expects a supplied MaskablePPO checkpoint. Compatible weights may exist elsewhere. [Pinned quickstart](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/README.md)
- The Windows host exposes .NET SDK 9.0.318. Docker and Podman commands were absent, the standard Docker Desktop CLI path was absent, WSL listing returned usage text, and `python --version` resolved to a Store alias without an interpreter. A usable Linux container runtime and Python 3.11+ interpreter remain unverified.

## Execution criteria

On a Linux container host with Python 3.11+, pin the image by digest and use the pinned riftgym source. Start one offline instance and run a scripted or seeded random duel before seeking model weights. Capture launch logs, observation/action dimensions, reset and step behavior, episode termination and repeatability for a fixed seed and actions. Validate the documented 110-value observations and 13 actions against the runtime. Record platform, dependency versions and the command used. Use a compatible verified checkpoint for policy evaluation if one becomes available.

The manifest and configuration were checked without pulling layers. Local launch, rollout, checkpoint loading and throughput measurements remain pending.

## Checkpoint-free smoke test prepared on 2026-12-09

The upstream evaluation tests require weights. The [LeagueAI smoke test](../../scripts/brokenwings_smoke.py) runs two episodes against the built-in opponent with the same seeded action sequence. It checks the space, resets, observations, rewards and episode completion. A trace mismatch calls for investigation of reset and step timing. A match applies to these two runs.

On a Linux amd64 host with Docker and Python 3.11+, run from the project checkout:

```bash
set -e
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'riftgym @ git+https://github.com/MiscellaneousStuff/riftgym.git@d583a5dfb7109db936466c2c596e6cd7f954cec2'
image=ghcr.io/miscellaneousstuff/brokenwings@sha256:46d84e0af56a8cf736f9f9eaf0a67ec0782db26daa58a5027cc80d193471a0fc
docker pull --platform linux/amd64 "$image"
docker tag "$image" leagueai-brokenwings-smoke:46d84e0af56a
docker version
python --version
python -m pip freeze
timeout 300s python scripts/brokenwings_smoke.py
```

Save stdout and stderr together with hardware details. The launcher binds to loopback and uses the headless server entrypoint. A working run is the prerequisite for policy evaluation and throughput measurements.

## GitHub Actions result on 2026-12-09

**Smoke test passed. Repeatability remains open.** The Ubuntu 24.04 runner pulled the pinned amd64 image and completed two episodes against the built-in opponent. Both episodes passed the 110-value observation and 13-action checks. Python 3.12.3, Gymnasium 1.4.0 and NumPy 2.5.5 were used. [GitHub Actions run 48367662561](https://github.com/FunnySkillz/LeagueAI/actions/runs/48367662561)

| Episode | Steps | Total reward | Outcome |
| --- | ---: | ---: | --- |
| 1 | 20 | -10.98454 | Terminated |
| 2 | 80 | -0.55743 | Truncated at the step limit |

Both episodes used seed 42 and the same action sequence, but their trace hashes differed. This reproduces the launcher and interaction path. It leaves seeded repeatability and policy reproduction open.

### Next experiment

Record the initial observation and first differing step. Compare repeated resets on one server with single episodes on fresh containers to isolate state carried across resets. The wrapper seeds its Python generator, the server reset request carries no seed, and each step reads a fixed number of observations after sending the action. These are leads for diagnosing the divergence. [Pinned Gym wrapper](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/env/lol_gym.py) · [Pinned reset and step implementation](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/env/lol_env.py)

## Repeatability diagnostic on 2026-12-09

The diagnostic completed four episodes with seed 42 and the same sequence of action IDs against the built-in opponent. Both comparisons first diverged in the reset observation, before the first policy action. In each comparison, only fields 58 and 59 differed at reset. The pinned encoder maps those zero-based indices to the opponent's normalized position coordinates. [Diagnostic run](https://github.com/FunnySkillz/LeagueAI/actions/runs/48406162059) · [Diagnostic code](https://github.com/FunnySkillz/LeagueAI/commit/dd1ec0f29022b1f5edfcc6fb730c9f781b1d7b47) · [Pinned encoder](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/lib/encoding.py)

| Comparison | First difference | Reset fields | Episode lengths |
| --- | --- | --- | --- |
| Two resets on one server | Reset | 58, 59 | 23, 30 |
| First reset on two fresh containers | Reset | 58, 59 | 23, 21 |

Reset variance persists on fresh containers, so a preceding episode is unnecessary for the divergence. The test did not identify the cause. The next control should claim both champions and leave the opponent idle, then rerun both comparisons. If the starting coordinates stabilize, repeat with the built-in opponent and inspect reset acknowledgement and tick timing. If they still vary with an idle opponent, inspect the server reset and observation order before pursuing exact replay.

## Claimed-idle opponent control

The bridge claimed both champions and sent commands only to the player. The two reused-server episodes and the two fresh-container episodes matched at reset. The first difference moved to step 2 for the reused server and step 1 for fresh containers. The fresh pair first differed in four projectile position fields after the same action ID 10, with zero reward in both runs. Episode lengths were 48 and 80 on the reused server, and 48 and 31 on fresh servers. [Control run](https://github.com/FunnySkillz/LeagueAI/actions/runs/48406725959)

This supports the built-in opponent as a contributor to reset variance in the observed pairs. It also shows an independent repeatability gap after reset. The client decodes action IDs against the current observation, sends commands, and reads eight observation messages per step in this configuration. Its reset waits for claimed champions to be alive and for the settle interval to elapse. A message count alone gives no evidence that the first returned frame reflects command application. [Pinned bridge client](https://github.com/MiscellaneousStuff/riftgym/blob/d583a5dfb7109db936466c2c596e6cd7f954cec2/src/riftgym/env/lol_env.py)

The follow-up matrix compares movement-only, attack-only, a second seed with mixed actions, and a built-in opponent comparison. It records tick deltas, action masks, observed positions, and container cleanup.

## Repeatability matrix

All four Linux jobs completed using the pinned amd64 image, pinned riftgym source, Gymnasium 1.4.0 and NumPy 2.5.5. Each job ran two episodes on one server and one episode on each of two fresh servers. [Matrix run](https://github.com/FunnySkillz/LeagueAI/actions/runs/48407201818)

| Case | First difference, reused / fresh | First differing observation | Episode lengths, reused then fresh |
| --- | --- | --- | --- |
| Claimed idle, movement, seed 42 | Step 1 / step 1 | Player x and y | 80, 80 / 80, 80 (capped) |
| Claimed idle, attack, seed 42 | Step 1 / step 1 | Player x and y | 59, 59 / 59, 59 (terminated) |
| Claimed idle, mixed, seed 99 | Step 1 / step 1 | Player x | 20, 19 / 21, 19 (terminated) |
| Built-in opponent, mixed, seed 42 | Reset / reset | Opponent x and y | 18, 80 / 20, 22 |

With the idle control, the opponent's recorded start and final coordinates were (7300, 7300) in all 12 episodes. Masks were 13-element boolean arrays throughout. Movement and attack each had zero selected masked actions. The idle mixed case had one per episode and the built-in mixed case had 2–20. All 16 episodes had strictly increasing game ticks at observation boundaries. The gap between reset and the first returned step ranged from 267.524 to 287.943 ms of game time across the matrix. All four jobs passed their container cleanup checks.

The interface works and idle reset observations matched in this matrix. Exact step replay still fails without an active opponent, spells, or masked actions. The observed tick deltas vary, but these measurements give no command-application timestamps. Keep Brokenwings as the working integration reference. Use the movement-only case to compare one fixed absolute position command and capture the reset frame, server tick and first movement frame on each run. A deterministic baseline needs an observed command application boundary or an explicit fixed-tick step contract. If the image exposes neither, record that limitation and evaluate an independently controlled offline environment for exact replay.

## Completed diagnostic work

1. Ran the claimed-idle control on a reused server and fresh containers. [Control run](https://github.com/FunnySkillz/LeagueAI/actions/runs/48406725959)
2. Audited the pinned reset and step paths for seeding, the settle interval and observation delivery.
3. Ran the movement-only case to remove spell selection and cooldowns from the comparison.
4. Ran the attack-only case to check divergence under a single repeated action.
5. Ran mixed inputs with seed 99 to check whether the result depended on the original seed.
6. Repeated the built-in opponent case under the same instrumentation.
7. Validated action-mask shape and type and recorded selections marked invalid by the current mask.
8. Measured initial and first-step positions and audited game-tick progression.
9. Verified container cleanup after each matrix job.
10. Published the exercised harness on main and recorded the reproducible commands and next decision gate.

## Rerun the diagnostics

The [next experiment plan](../../docs/MS_R07_EXPERIMENT_PLAN.md) contains the fixed-command protocol and foundation decision criteria.

Use the Linux amd64 setup and digest above. Install the same first-level dependencies used in the matrix:

```bash
python -m pip install 'gymnasium==1.4.0' 'numpy==2.5.5' 'riftgym @ git+https://github.com/MiscellaneousStuff/riftgym.git@d583a5dfb7109db936466c2c596e6cd7f954cec2'
timeout --signal=INT --kill-after=15s 480s python scripts/brokenwings_smoke.py --idle-opponent --actions movement --seed 42
timeout --signal=INT --kill-after=15s 480s python scripts/brokenwings_smoke.py --idle-opponent --actions attack --seed 42
timeout --signal=INT --kill-after=15s 480s python scripts/brokenwings_smoke.py --idle-opponent --actions mixed --seed 99
timeout --signal=INT --kill-after=15s 480s python scripts/brokenwings_smoke.py --actions mixed --seed 42
```
