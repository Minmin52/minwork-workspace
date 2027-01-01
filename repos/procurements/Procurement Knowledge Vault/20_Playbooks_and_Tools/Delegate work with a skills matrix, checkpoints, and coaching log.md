---
id: "PM-TEAM-COACH"
type: "playbook"
domain: "People and governance"
module: "M07"
evidence_id: "E07"
kpi_ids: ["K11", "K12"]
aliases: ["E07", "team management pack", "delegation playbook", "skills matrix", "coaching log", "đào tạo và giao việc"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "P-CMI-STD", "P-CIPD-PERF"]
requires: ["[[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix]]", "[[10_Knowledge/Diagnose performance gaps before coaching or escalating]]", "[[10_Knowledge/Align Sales, Finance, Quality, and Operations on shared trade-offs]]"]
constrains: ["[[10_Knowledge/Balance operational capacity load against OTIF service targets]]", "[[10_Knowledge/Confirm decision authority for the whole exposure]]"]
uses_input: ["[[30_Cases/M07-M09 cross-functional trade-off, SOP control, and AI verification gate]]"]
produces: ["[[20_Playbooks_and_Tools/Run WBR and MBR cadences with an auditable SOP and risk log]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---

# Delegate work with a skills matrix, checkpoints, and coaching log

Build deliverable `E07` to transfer execution without losing quality, capacity control, or decision authority. Measure readiness (`K12`) from observed independent work, not attendance. [[40_Sources/S-MGMT-V3#M07-People|S-MGMT-V3 · M07 · L1062–L1134]] · [[40_Sources/P-CIPD-PERF|P-CIPD-PERF]]

## Required field blueprint (`E07`)

Follow `Template_Fields_V3.csv` (`FIELD_BLUEPRINT_ONLY_NOT_FORMULA_WORKBOOK`):

| Field group | Required metadata |
| --- | --- |
| Delegation scope | `Role`, `Goals`, `Task`, `Outcome`, `Definition of Done`, `Authority`, `Resources` |
| Control and backup | `Checkpoint`, `Escalation`, `Skill Evidence`, `Backup` |
| Development loop | `Feedback`, `Development Action`, `Review Date`, `Observed Result` |

## Work through it

1. Define the task outcome, Definition of Done, authority limit, resources, and escalation trigger in writing.
2. Assign a trained backup for every critical recurring task before delegating ownership.
3. Score each person-task pair using observed evidence and compute `K12` (`Demonstrated-independent pairs / required pairs`). [[40_Sources/S-MGMT-METRICS#K12|S-MGMT-METRICS · K12]]
4. Check qualified productive hours against task load (`K11`) so delegation does not overload one lead.
5. When a gap appears, diagnose all five CIPD factors before coaching or escalating: role clarity, competence, feedback, opportunity, and motivation. [[40_Sources/P-CMI-STD|P-CMI-STD]]
6. Record specific feedback, one development action, a review date, and the observed task result.

## Check the result

Keep pending pairs separate from verified pairs in `K12`. Require repeat evidence whenever a SOP, tool, or SKU risk changes. Escalate formal underperformance steps with HR under applicable labor rules.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix|Delegate outcomes with decision rights, checkpoints, and skills matrix]] · [[10_Knowledge/Diagnose performance gaps before coaching or escalating|Diagnose performance gaps before coaching or escalating]] · [[10_Knowledge/Align Sales, Finance, Quality, and Operations on shared trade-offs|Align Sales, Finance, Quality, and Operations on shared trade-offs]]
- **Constrains:** [[10_Knowledge/Balance operational capacity load against OTIF service targets|Balance operational capacity load against OTIF service targets]] · [[10_Knowledge/Confirm decision authority for the whole exposure|Confirm decision authority for the whole exposure]]
- **Uses input:** [[30_Cases/M07-M09 cross-functional trade-off, SOP control, and AI verification gate|M07-M09 cross-functional trade-off, SOP control, and AI verification gate]]
- **Produces:** [[20_Playbooks_and_Tools/Run WBR and MBR cadences with an auditable SOP and risk log|Run WBR and MBR cadences with an auditable SOP and risk log]]
