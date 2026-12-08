# MS04A — Maknee replay dataset
Status: supplied inventory lead; not downloaded or validated locally.
Source: [MS-R04 attachment](../../docs/sources/MS_R04_DATASETS_2026-12-08.md).

## Resources
- [Organized decoded replay packets](https://huggingface.co/datasets/maknee/league-of-legends-decoded-replay-packets)
- [Season 12 unorganized collection](https://huggingface.co/datasets/maknee/league-of-legends-decoded-replay-packets-s12-unorganized)
- [Replay Gym processing library](https://github.com/Maknee/league-of-legends-decoded-replay-packets-gym)
- [Patch 12.22 sample directory](https://huggingface.co/datasets/maknee/league-of-legends-decoded-replay-packets/tree/main/12_22)

## Supplied findings
The organized collection reportedly exceeds 700,000 matches and 1 TB, superseding the approximately 140,000-replay historical reference. The publisher declares Apache-2.0 according to the supplied research; underlying game-data rights require separate review. This is not a verified blanket reuse permission.
A small compressed JSONL batch is reported as 86.6 MB, but no exact filename, revision or checksum was supplied. Resolve those before selecting a sample; no full-collection download is needed merely to inspect the format.
Reported events include movement, spell casts, attacks, damage, purchases and game-state changes. A Rust parser and OpenLeague5 action-prediction example are mentioned; exact source locations and compatibility remain to be established.

## Essential distinction
Replay Gym replays recorded events; it does not simulate counterfactual actions. It may support imitation-learning workflows but cannot replace an interactive simulator for PPO combat training.

## Verification checklist for an authorized experiment
- Pin dataset revision, chosen filename, compressed/uncompressed size and checksum.
- Inspect license files, provenance and applicable data rights.
- Confirm patch/champion coverage, event schema, timestamps, labels and missing fields.
- Measure parsing success and establish train/evaluation separation by match to avoid leakage.
- Verify parser/library versions and example model requirements.
- Record exact commands and findings before treating the sample as usable training data.

No data download, parser execution or training is authorized by this documentation import alone.
