# MiscellaneousStuff research index
Current direction, 2026-12-08: understand the entire research ecosystem and start where publicly available research ends, not where it began.
The supplied inventory is complete (MS-R01). MS-R02 historical summary is complete as supplied, MS-R03 is partial, MS-R04 inventory is complete with runtime verification pending, MS-R05 publication analysis is complete as supplied, MS-R06 is next, and MS-R07 is pending.
This update documents the assignment only. Do not start research execution, compilation, training or implementation from these notes without the next assignment.

| Assignment | Status | Planned dates | Note |
| --- | --- | --- | --- |
| MS-R01 — Identify 19 repositories | Completed: supplied inventory | Dec 8, 2026 | [Inventory](MS01%20Repository%20Inventory.md) |
| MS-R02 — Chronological history | Complete as supplied; exact commit dates open | Dec 8–9, 2026 | [Timeline](MS02%20Development%20Timeline.md) |
| MS-R03 — Source and dependencies | Partial | Dec 9–10, 2026 | [Dependencies](MS03%20Dependency%20Graph.md) |
| MS-R04 — Datasets and models | Inventory complete; runtime verification pending | Dec 10–11, 2026 | [Data/models](MS04%20Datasets%20and%20Models.md) |
| MS-R05 — Publications | Complete as supplied | Dec 11–12, 2026 | [Findings](MS05%20Research%20Findings.md) |
| MS-R06 — Reusable components | Next | Dec 12–13, 2026 | [Reuse](MS06%20Reusable%20Components.md) |
| MS-R07 — Foundation / reproducible baseline | Pending | Dec 14, 2026 | [Decision](MS07%20Architecture%20Decision.md) |

Dates are planning targets, not scheduled automation. Research MS-R02–MS-R06 is to be completed in discussion first; Codex primarily handles compilation, execution, testing and implementation after an assignment. No new simulator, frontend, unrelated engine research or premature foundation decision.
R01–R09 and R08 discoveries remain preserved background; their prior next-task ordering is superseded.

Source: [supplied ecosystem research](../../docs/sources/MS_ECOSYSTEM_2026-12-08.md). These notes distinguish imported findings from locally verified results.

## Latest imported findings
- [MS-R02 history source](../../docs/sources/MS_R02_HISTORY_2026-12-08.md): history established; exact repository start/stop commit dates remain unverified.
- [MS-R03 source-analysis source](../../docs/sources/MS_R03_SOURCE_ANALYSIS_2026-12-08.md): riftgym is training/interface infrastructure, not an engine; source inspection remains partial.
- [MS03A Module Reuse Matrix](MS03A%20Module%20Reuse%20Matrix.md): supplied reuse/adaptation candidates, not locally tested components.
The latest attachments claim 34- and 36-note downloadable vaults but supply no archive. Only the files actually present in this repository are confirmed.

## MS-R04 inventory update
The [dataset/model inventory](MS04%20Datasets%20and%20Models.md) is complete as supplied, with downloads and runtime verification pending. New notes: [Maknee dataset](MS04A%20Maknee%20Replay%20Dataset.md) and [experiment queue](MS04B%20Experiment%20Queue.md).
The source claims a 39-note vault, but no archive was supplied; only repository files are confirmed. MS-R05 is next, MS-R03 remains partial, and MS-R06/MS-R07 remain pending.
