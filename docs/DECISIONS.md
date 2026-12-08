# Decision log
## DEC-001 — Project identity and repository
Status: accepted and implemented, 2026-12-08.
Project: LeagueAI. Repository: https://github.com/FunnySkillz/LeagueAI.
Documentation is version-controlled on main.

## DEC-002 — Simulator foundation
Status: open; supersedes the earlier supplied option C selection.
The supplied preliminary research recommended an independent C# engine plus reusable riftgym infrastructure. The user's subsequent clarification requires a broader engine investigation and technical validation before selection.
Evaluate existing engines, forks, integration approaches and an independent implementation. R08 discovery is complete; R04 + R01 validation is next. Target decision: 2026-12-14, subject to evidence.

## DEC-003 — Evidence classification
Status: accepted.
Use Documented (inspected source/documentation), Reported (external claims), Reproduced (independently executed) and Proposed (unimplemented ideas). Imported research is supplied evidence; do not imply this repository's maintainers independently rechecked every claim.
Record source/revision, date, verification owner and commands/results when available.

## DEC-004 — MVP scope and schedule
Status: planning assumption.
Target MVP 2027-03-01, approximately 12 weeks at 8–12 hours/week, for non-commercial research. First objective: a reproducible environment for training and evaluating our own agents. Full 5v5 and frontend are later work. Reassess effort and dates after the first successful simulation run.

## DEC-005 — Candidate validation order
Status: research execution plan, 2026-12-08; no simulator selected.
Incorporate the supplied 14-candidate R08 discovery. Investigate Brokenwings/riftgym first, LeagueSandbox RL/pylol as fallback, Rift Clash if licensing is resolved, Mini HoK for learning architecture, and league-sim for combat/data components. Limit Brokenwings bring-up to two development days. Candidate capabilities, fork equivalence, licenses and local performance remain subject to verification.

## DEC-006 — Ecosystem history before execution
Status: latest user direction, 2026-12-08; supersedes DEC-005's immediate execution order.
MS-R01 supplied inventory is complete. Reconstruct MS-R02 history, then assess dependencies, data/models, publications and reuse through MS-R06 in discussion. MS-R07 selects the foundation. Defer unrelated engines, simulator development, frontend, compilation and execution until assigned. Goal: start where the latest publicly accessible work ends.
The eight requested research notes are created as documentation; pending analysis is not marked complete. Add verified site links and a progress-documentation convention without claiming a completed history or publication analysis.

## DEC-007 — Incorporate history and partial source analysis
Status: documentation update, 2026-12-08.
MS-R02 historical timeline is established in supplied research; exact repository commit boundaries remain open. MS-R03 is partial with reported code/dependency/protocol findings and possible defects. MS-R04 datasets/models/checkpoints/browser demonstrations is next. MS-R05–MS-R07 remain pending. No new execution or implementation authorization is inferred. Preserve author-reported performance and reuse candidates separately from local verification.

## DEC-008 — MS-R04 inventory recorded
Status: documentation update, 2026-12-08. Inventory complete as supplied, runtime verification pending. MS-R03 remains partial; MS-R05 detailed publication analysis is next. Replay/imitation-learning and interactive RL are separate research tracks. E01–E06 are proposals only; no dataset download, model execution or simulator selection is implied.

## DEC-009 — Publication analysis incorporated
Status: documentation update, 2026-12-08.
MS-R05 is complete at the supplied publication-analysis level. The resulting design rules are differential testing, correctness before optimization, lifecycle/stress testing, reward audits, independent opponents and separate throughput metrics. MS-R06 reusable-component analysis is next. Reported architecture, metrics and failure modes remain unverified locally.
