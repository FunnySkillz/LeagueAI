"""Run two checkpoint-free episodes against one headless Brokenwings server."""

import hashlib
import json
import logging
import math
import random
import struct
from contextlib import closing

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
    total_reward = 0.0
    for step, action in enumerate(actions, 1):
        observation, reward, terminated, truncated, _ = env.step(action)
        record(trace, env, observation)
        if not math.isfinite(reward):
            raise RuntimeError("Reward is not finite")
        trace.update(struct.pack("<id??", action, reward, terminated, truncated))
        total_reward += reward
        if terminated or truncated:
            return dict(
                steps=step, reward=total_reward, terminated=bool(terminated),
                truncated=bool(truncated), trace_sha256=trace.hexdigest(),
            )
    raise RuntimeError("Episode did not finish within the step limit")


def main():
    logging.basicConfig(level=logging.INFO)
    seed = 42
    rng = random.Random(seed)
    actions = [rng.randrange(13) for _ in range(80)]
    config = ContainerRunConfig(
        image="leagueai-brokenwings-smoke",
        tag="46d84e0af56a",
        pull_policy="never",
        entrypoint=("/usr/bin/tini", "--", "/app/entrypoints/server.sh"),
    )
    with ServerLauncher(n=1, run_config=config, port_ready_timeout_s=180) as launcher:
        with closing(LoLGymEnv(
            port=launcher.rl_ports[0],
            me_spot=(6700.0, 6700.0),
            opp_spot=(7300.0, 7300.0),
            claim_opp=False,
            omit_opp_action=True,
            max_episode_steps=len(actions),
        )) as env:
            if env.action_space.n != 13 or env.observation_space.shape != (110,):
                raise RuntimeError("Unexpected action or observation space")
            results = [episode(env, seed, actions) for _ in range(2)]

    print(json.dumps({
        "seed": seed,
        "action_count": 13,
        "observation_shape": [110],
        "trace_match": results[0]["trace_sha256"] == results[1]["trace_sha256"],
        "episodes": results,
    }, indent=2))


if __name__ == "__main__":
    main()
