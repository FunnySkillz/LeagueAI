"""Probe reset and observation timing on the pinned Linux Brokenwings image."""

import argparse
import json
import math
import signal
from time import monotonic_ns

from riftgym.env.lol_env import LoLEnv
from riftgym.launcher import ServerLauncher
from riftgym.run_configs import ContainerRunConfig

PLAYER = (6700, 6700)
OPPONENT = (7300, 7300)
MOVE = {"type": "move", "client_id": 0, "x": 6910, "y": 6910}
HORIZONS_MS = (100, 200, 300)
FRAME_COUNT = 32


def fail_on_timeout(signum, frame):
    raise TimeoutError("Bridge trial exceeded 30 seconds wall time")


def emit(event, **fields):
    print(json.dumps({"event": event, **fields}, allow_nan=False), flush=True)


def snapshot(observation):
    champions = {c["client_id"]: c for c in observation["champs"]}
    return {
        "tick": observation["tick"],
        "host_ns": monotonic_ns(),
        "player": [champions[0]["x"], champions[0]["y"]],
        "opponent": [champions[1]["x"], champions[1]["y"]],
    }


def tap(frame, origin):
    return {
        "offset_ms": round(frame["tick"] - origin, 6),
        "position": frame["player"],
    }


def trial(env, trial_id, move):
    signal.alarm(30)
    try:
        reset = snapshot(env.reset())
        payload = MOVE if move else None
        send_started_ns = monotonic_ns()
        if move:
            env._bridge.send(MOVE)  # Pinned internal bridge, to bypass action-ID decoding.
        send_returned_ns = monotonic_ns()
        emit("trial_start", trial=trial_id, reset=reset, payload=payload,
             send_started_ns=send_started_ns, send_returned_ns=send_returned_ns)

        frames = []
        for index in range(1, FRAME_COUNT + 1):
            frame = snapshot(env._bridge.recv())
            frames.append(frame)
            emit("frame", trial=trial_id, index=index, **frame)

        previous = reset
        first = None
        for frame in frames:
            dx = frame["player"][0] - reset["player"][0]
            dy = frame["player"][1] - reset["player"][1]
            if (dx + dy) / math.sqrt(2) >= 1:
                first = frame
                break
            previous = frame
        aligned = {}
        if first is not None:
            for horizon in HORIZONS_MS:
                sample = next((f for f in frames if f["tick"] - first["tick"] >= horizon), None)
                if sample is not None:
                    aligned[str(horizon)] = tap(sample, first["tick"])

        ticks = [reset["tick"], *(f["tick"] for f in frames)]
        summary = {
            "trial": trial_id,
            "move": move,
            "reset_matches_spawn": (
                math.dist(reset["player"], PLAYER) < 0.01
                and math.dist(reset["opponent"], OPPONENT) < 0.01
            ),
            "opponent_stationary": all(f["opponent"] == reset["opponent"] for f in frames),
            "player_stationary": all(f["player"] == reset["player"] for f in frames),
            "ticks_increasing": all(b > a for a, b in zip(ticks, ticks[1:])),
            "first_motion_ms": round(first["tick"] - reset["tick"], 6) if first else None,
            "last_stationary_ms": round(previous["tick"] - reset["tick"], 6) if first else None,
            "eighth_frame": tap(frames[7], reset["tick"]),
            "aligned": aligned,
        }
        emit("trial_result", **summary)
        return (
            summary["reset_matches_spawn"]
            and summary["opponent_stationary"]
            and summary["ticks_increasing"]
            and ((first is not None and len(aligned) == len(HORIZONS_MS)) if move
                 else summary["player_stationary"])
        )
    finally:
        signal.alarm(0)


def run_server(config, trial_ids, move):
    with ServerLauncher(n=1, run_config=config, port_ready_timeout_s=60) as launcher:
        with LoLEnv(
            port=launcher.rl_ports[0],
            claim_ids=[0, 1],
            spots=[
                {"client_id": 0, "x": PLAYER[0], "y": PLAYER[1]},
                {"client_id": 1, "x": OPPONENT[0], "y": OPPONENT[1]},
            ],
        ) as env:
            return [trial(env, trial_id, move) for trial_id in trial_ids]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("stationary", "reused", "fresh"))
    parser.add_argument("--trials", type=int, required=True, choices=range(1, 11))
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, fail_on_timeout)
    config = ContainerRunConfig(
        image="leagueai-brokenwings-smoke",
        tag="46d84e0af56a",
        pull_policy="never",
        entrypoint=("/usr/bin/tini", "--", "/app/entrypoints/server.sh"),
    )
    trial_ids = range(1, args.trials + 1)
    if args.mode == "fresh":
        results = [run_server(config, [i], move=True)[0] for i in trial_ids]
    else:
        results = run_server(config, trial_ids, move=args.mode == "reused")
    emit("batch_result", mode=args.mode, total=len(results), passed=sum(results))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
