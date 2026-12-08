# Research and development plan

> Current direction (2026-12-08): MS-R01 supplied inventory of 19 repositories is complete. MS-R02 historical summary is complete as supplied, MS-R03 source analysis is partial, and MS-R04 inventory is complete with runtime verification pending; MS-R05 is next; MS-R06–MS-R07 remain pending. Research execution and implementation are not authorized by this documentation update. The previous R04 + R01 / alternative-engine execution order is deferred. See the [MS research index](../Research/MiscellaneousStuff/MS00%20Research%20Index.md).
Source: [supplied plan](sources/DEVELOPMENT_PLAN_2026-12-08.md), reconciled with subsequent user clarification.

## Objective and assumptions
Non-commercial AI research with maximum practical reuse of open-source software. First deliverable: a functioning, reproducible simulation environment to train and evaluate our own RL agents.
Start 2026-12-08; target 2027-03-01; estimated commitment 8–12 hours/week. These are planning assumptions, not validated estimates. Full 5v5 is outside the initial MVP.

## Current reality
Completed: preliminary research and R08 candidate discovery supplied by the user, local documentation setup, GitHub repository and initial publication. Deferred: R04 + R01 technical validation using the [candidate shortlist](R08_ALTERNATIVE_ENGINES.md).
Outstanding: source-level comparison, build/dependency/license validation, simulator selection, baseline execution and benchmarks.
The earlier supplied independent-engine selection is superseded by the user's instruction to finish a broader simulator investigation first.

## Tracking
[Roadmap](../ROADMAP.md) contains milestones and the Dec 8–14 research sprint.
[Task board](TASKS.md) records R01–R09, priorities and acceptance criteria.
[Decision log](DECISIONS.md) distinguishes accepted workflow decisions from open architecture choices.
[Research](RESEARCH.md) preserves supplied findings and their provenance.

## Knowledge organization
Use Documented, Reported, Reproduced and Proposed labels. A supplied research assertion is not automatically independently verified here.
Use R01–R09 as stable research references.

The original source plan describes 17 Obsidian notes; the latest R08 attachment claims an expanded 31-note vault. No archive or individual notes were supplied; extraction and installation are not complete. Existing repository Markdown remains the working knowledge base. Do not claim that a vault was created or downloaded.

## Review and experiments
Each experiment should record question, source/revision, environment/hardware, dependency versions, command, seed, scenario, expected outcome, observed outcome, raw logs, classification and next action.
At weekly review, update completed tasks, blockers, decisions, actual time spent, milestone forecast and next sprint. Reassess the schedule after the first successful simulation run.
