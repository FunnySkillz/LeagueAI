# R08 — Alternative simulation engines

Research date: 2026-12-08. **Candidate discovery complete; technical validation outstanding.**

Provenance: [user-supplied research](sources/R08_ALTERNATIVE_ENGINES_2026-12-08.md). Findings below are imported from that attachment, not independently rechecked in this documentation update. No candidate has been locally compiled or benchmarked. Simulator selection remains open.

## Candidate register

| ID | Candidate | Supplied description | Priority / role |
| --- | --- | --- | --- |
| R08-01 | [Brokenwings](https://gitgud.io/SSL/brokenwings/-/tree/master) | C# Season 1 server; public source fork reported on GitGud | Very high; first reproduction candidate |
| R08-02 | [LeagueSandbox RL](https://github.com/MiscellaneousStuff/LeagueSandbox-RL-Learning) | C#/Python, patch 4.20, Redis RL interface; reported AGPL-3.0 | Very high; fallback |
| R08-03 | [LoLServer](https://github.com/phillipchain/LoLServer) | C# MOBA server framework | High; compare architecture |
| R08-04 | [league-sim](https://github.com/chaodhib/league-sim) | Rust/WASM damage, items, ability sequences and data parser; reported MIT; documented scope reportedly Kha'Zix and stationary targets | High; component candidate, not primary engine in supplied shortlist |
| R08-05 | [Chronobreak](https://github.com/Shadoukita/Chronobreak) | C# legacy server proof of concept | Medium |
| R08-06 | [LeagueSandbox](https://github.com/LeagueSandbox/GameServer) | Original C# patch 4.20 server | Medium |
| R08-07 | [LeagueOfLegendsV2](https://github.com/Louisdelez/LeagueOfLegendsV2) | Mixed technology; modern client emulator research | Low; assess fit with offline/headless requirements |
| R08-08 | [lolsim](https://github.com/eseidel/lolsim) | Simplified champion combat | Medium |
| R08-09 | [Rift Clash](https://github.com/JaronKBragg7337/rift-clash) | TypeScript independent MOBA; headless 5v5 and scripted AI described | Medium; license and fidelity unresolved |
| R08-10 | [Project Taric lead](https://github.com/Estaed) | Headless bot-lane RL research; supplied URL is an account, not a confirmed repository | Discovery lead; repository availability unverified |
| R08-11 | [Honor of Kings AI](https://github.com/tencent-ailab/hok_env) | MOBA reinforcement learning infrastructure | Cross-game architecture reference |
| R08-12 | [Mini Honor of Kings](https://github.com/tencent-ailab/mini-hok) | Lightweight multi-agent training | Shortlisted learning architecture reference |
| R08-13 | [MOBA-Env](https://github.com/aagrawal05/MOBA-Env) | Unity/C# ML-Agents implementation | Cross-game reference |
| R08-14 | [ReyEngine](https://github.com/TheKillerey/ReyEngine) | Modern League asset/champion simulation research | Verify provenance, scope and suitability |

## Significant supplied findings

- Brokenwings source forks were discovered beyond the previously unavailable GitHub URL. A public fork is not proof that the author's RL bridge, performance changes or trained-checkpoint protocol are available. Verify exact fork/revision relationships and script provenance.
- LeagueSandbox RL reportedly has Redis-based RL integration and headless operation described by pylol. The attachment reports that the original LeagueSandbox project was archived following a Riot cease-and-desist in August 2022. Treat that historical claim as supplied research pending source verification; review code and content provenance separately.
- Rift Clash documentation reportedly describes 16 champions, over 60 items, minions, last-hitting, jungle objectives, pathfinding, collision, crowd control, skillshots and scripted opponents. These are reported capabilities, not locally tested behavior. No explicit license was visible to the supplied researcher; neither reuse permission nor actual League fidelity is established.
- league-sim is a possible damage/item/data-processing reference; its reported limited combat scope does not satisfy the primary simulator requirements.
- No publicly available, verified, complete modern League simulator was established by this research. This is the outcome of the supplied search, not proof that none exists.

## Shortlist and execution order

1. Brokenwings + riftgym: verify available image/source, protocol and checkpoint compatibility, then attempt reproduction if permitted.
2. LeagueSandbox RL + pylol: fallback with reported existing RL integration.
3. Rift Clash: evaluate independent engine capabilities if licensing is resolved.
4. Mini HoK: study multi-agent training architecture; not a League-mechanics replacement.
5. league-sim: inspect reusable combat/item/data components.

The supplied plan proposes a maximum of two development days for the Brokenwings bring-up attempt before moving to the fallback. Record time spent, exact blockers and commands. This is an effort cap, not a scheduled background job or an assertion that work has begun.

## Next task — R04 + R01

- Pin the riftgym revision; inspect its simulator client, action/observation encoding, reset/step flow, transport, ports and protocol version assumptions.
- Trace which engine interface the documented image exposes and whether public Brokenwings forks include it. Do not equate public source with the training build.
- Verify access and applicable terms for ghcr.io/miscellaneousstuff/brokenwings:release; record digest/platform when accessible.
- Inspect Docker orchestration, runtime dependencies, checkpoints and model/observation compatibility.
- Identify engine-independent training, evaluation, masking, checkpoint and opponent-sampling modules; record paths, licenses and adaptation work.
- Attempt only feasible authorized reproduction; record exact commands/results and fall back when blocked or the effort cap is reached.

## Outstanding validation

All candidates need appropriate source/revision, license/content provenance, dependencies, patch/mechanics coverage, build/run and throughput evidence before a foundation decision. Preserve the distinction between Documented, Reported, Reproduced and Proposed evidence.

The attachment describes a vault expanded to 31 notes, but supplies no ZIP or note contents. This repository does not claim that vault has been received or installed.
