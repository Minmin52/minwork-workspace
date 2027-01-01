---
id: "CM-OPS-GOVERNANCE"
type: "case"
domain: "Operations and governance"
module: "M08"
evidence_id: "E08"
kpi_ids: ["K08a", "K08b", "K08c", "K12"]
case_id: "MGMT-GOV-01"
aliases: ["M07 M08 M09 case", "SOP handover case", "cross-functional conflict", "AI verification gate", "E09 test log"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "P-CIPD-PERF", "P-ASQ-PDCA", "P-NIST-AI"]
requires: ["[[10_Knowledge/Align Sales, Finance, Quality, and Operations on shared trade-offs]]", "[[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices]]", "[[10_Knowledge/Pilot AI document extraction with Finance controls]]"]
constrains: ["[[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]"]
uses_input: ["[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]"]
produces: ["[[20_Playbooks_and_Tools/Delegate work with a skills matrix, checkpoints, and coaching log]]", "[[20_Playbooks_and_Tools/Run WBR and MBR cadences with an auditable SOP and risk log]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---

# M07-M09 cross-functional trade-off, SOP control, and AI verification gate

> [!caution] SIMULATED Governance Scenario
> This synthesized scenario illustrates `M07`, `M08`, and `M09` control gates (`E07`, `E08`, `E09`) using Management V3 templates. It does not represent a live company audit or employer outcome.

## Scenario context

A B2B food distributor prepares to hand over weekly AR and invoice-matching preparation from the Operations Manager to a team lead, then test an AI-assisted invoice extraction draft. Sales pushes to release a delayed customer order despite overdue AR. Quality rejects one inbound chilled lot. [[40_Sources/S-MGMT-V3#M07-Stake|S-MGMT-V3 · M07 · L1111–L1134]]

## Gate sequence and controls

| Stage | Control test | Required evidence | Stop condition |
| --- | --- | --- | --- |
| **1. Cross-functional trade-off (`M07`)** | Separate commercial urgency from credit limit and food safety. | Written trade-off note with Sales, Finance, Quality, and Ops sign-off. | Never bypass `Quality Hold` or credit authority verbally. |
| **2. Delegation and `K12` (`E07`)** | Team lead runs one complete cycle independently with a trained backup. | Observed task log, `Definition of Done`, checkpoint review date. [[40_Sources/P-CIPD-PERF|P-CIPD-PERF]] | Attendance or shadowing does not count as independent readiness. |
| **3. SOP and `K08` control (`E08`)** | Run trigger, exception, and handover checks before automation. | Versioned SOP, RACI matrix, `K08a/b/c` refresh log, PDCA action row. [[40_Sources/P-ASQ-PDCA|P-ASQ-PDCA]] | Block automated posting if `K08b > 0` or `K08c > 0` unexplained. |
| **4. Held-out AI / flow test (`E09`)** | Test Power Query/AI output on unseen invoices containing duplicates, missing dates, and credit notes. | `Assistant/Automation Test Log` with error severity, duplicate guard, recovery step, and reviewer. [[40_Sources/P-NIST-AI|P-NIST-AI]] | Do not move to live use without human sign-off and rollback path. |

## Check the result

Confirm total review plus correction time beats the manual baseline **without** increasing decision-impacting errors. Keep financial posting, bank-detail changes, and hold releases under authorized human owners.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Align Sales, Finance, Quality, and Operations on shared trade-offs|Align Sales, Finance, Quality, and Operations on shared trade-offs]] · [[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices|Turn recurring work into auditable SOPs, RACI, and control matrices]] · [[10_Knowledge/Pilot AI document extraction with Finance controls|Pilot AI document extraction with Finance controls]]
- **Constrains:** [[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix|Delegate outcomes with decision rights, checkpoints, and skills matrix]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]]
- **Uses input:** [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]]
- **Produces:** [[20_Playbooks_and_Tools/Delegate work with a skills matrix, checkpoints, and coaching log|Delegate work with a skills matrix, checkpoints, and coaching log]] · [[20_Playbooks_and_Tools/Run WBR and MBR cadences with an auditable SOP and risk log|Run WBR and MBR cadences with an auditable SOP and risk log]]
