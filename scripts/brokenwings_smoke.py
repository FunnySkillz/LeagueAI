"""Compare repeatability on reused and fresh headless Brokenwings servers."""

import argparse
import hashlib
import json
import logging
import math
import random
import struct
from contextlib import closing
from time import perf_counter

from riftgym.env.lol_gym import LoLGymEnv
from riftgym.launcher import ServerLauncher
from riftgym.run_configs import ContainerRunConfig


def record(trace, env, observation):
    if observation.shape != (110,) or not env.observation_space.contains(observation):
        raise RuntimeError("Observation does not match the published 110-value space")
    if not all(map(math.isfinite, observation)):
        raise RuntimeError("Observation contains non-finite values")
    trace.update(observation.astype("<f4", copy=False).tobytes())


def episode(env, seed, actions):
    trace = hashlib.sha256()
    observation, _ = env.reset(seed=seed)
    record(trace, env, observation)
    samples = [(observation.tolist(), None)]
    reset_tick = env._prev_obs["tick"]
    ticks = [reset_tick]
    invalid_actions = 0
    started = perf_counter()
    total_reward = 0.0
    for step, action in enumerate(actions, 1):
        mask = env.action_masks()
        if mask.shape != (13,) or mask.dtype.kind != "b":
            raise RuntimeError("Unexpected action mask")
        invalid_actions += not mask[action]
        observation, reward, terminated, truncated, _ = env.step(action)
        record(trace, env, observation)
        if not math.isfinite(reward):
            raise RuntimeError("Reward is not finite")
        trace.update(struct.pack("<id??", action, reward, terminated, truncated))
        samples.append((observation.tolist(), (action, reward, bool(terminated), bool(truncated))))
        ticks.append(env._prev_obs["tick"])
        total_reward += reward
        if terminated or truncated:
            return dict(
                steps=step, reward=total_reward, terminated=bool(terminated),
                truncated=bool(truncated), trace_sha256=trace.hexdigest(),
                reset_positions=positions(samples[0][0]),
                final_positions=positions(samples[-1][0]),
                reset_tick=reset_tick, elapsed_game_ms=ticks[-1] - reset_tick,
                first_step_game_ms=ticks[1] - reset_tick,
                nonincreasing_ticks=sum(b <= a for a, b in zip(ticks, ticks[1:])),
                masked_action_count=int(invalid_actions),
                step_wall_seconds=round(perf_counter() - started, 3),
            ), samples
    raise RuntimeError("Episode did not finish within the step limit")


def positions(values):
    return {
        "player": [round(values[i] * 14000, 3) for i in (3, 4)],
        "opponent": [round(values[i] * 14000, 3) for i in (58, 59)],
    }


def compare(left, right):
    for step, (a, b) in enumerate(zip(left, right)):
        if a != b:
            fields = [
                (index, x, y)
                for index, (x, y) in enumerate(zip(a[0], b[0]))
                if x != y
            ]
            return dict(
                first_difference=step,
                phase="reset" if step == 0 else "step",
                differing_observation_fields=len(fields),
                first_fields=fields[:12],
                left_positions=positions(a[0]),
                right_positions=positions(b[0]),
                left_action_reward_done=a[1],
                right_action_reward_done=b[1],
            )
    return dict(first_difference=None, equal_sample_count=len(left) == len(right))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--idle-opponent", action="store_true", help="Claim the opponent and send it no commands")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--actions", choices=("mixed", "movement", "attack"), default="mixed")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO)
    seed = args.seed
    rng = random.Random(seed)
    if args.actions == "attack":
        actions = [8] * 80
    else:
        action_count = 8 if args.actions == "movement" else 13
        actions = [rng.randrange(action_count) for _ in range(80)]
    config = ContainerRunConfig(
        image="leagueai-brokenwings-smoke",
        tag="46d84e0af56a",
        pull_policy="never",
        entrypoint=("/usr/bin/tini", "--", "/app/entrypoints/server.sh"),
    )
    def run_server(count):
        with ServerLauncher(n=1, run_config=config, port_ready_timeout_s=180) as launcher:
            with closing(LoLGymEnv(
                port=launcher.rl_ports[0],
                me_spot=(6700.0, 6700.0),
                opp_spot=(7300.0, 7300.0),
                claim_opp=args.idle_opponent,
                omit_opp_action=True,
                max_episode_steps=len(actions),
            )) as env:
                if env.action_space.n != 13 or env.observation_space.shape != (110,):
                    raise RuntimeError("Unexpected action or observation space")
                return [episode(env, seed, actions) for _ in range(count)]

    reused = run_server(2)
    fresh = [run_server(1)[0] for _ in range(2)]

    print(json.dumps({
        "seed": seed,
        "opponent": "claimed_idle" if args.idle_opponent else "built_in",
        "action_sequence": args.actions,
        "action_count": 13,
        "observation_shape": [110],
        "same_server": compare(reused[0][1], reused[1][1]),
        "fresh_servers": compare(fresh[0][1], fresh[1][1]),
        "same_server_episodes": [summary for summary, _ in reused],
        "fresh_server_episodes": [summary for summary, _ in fresh],
    }, indent=2))


if __name__ == "__main__":
    main()
