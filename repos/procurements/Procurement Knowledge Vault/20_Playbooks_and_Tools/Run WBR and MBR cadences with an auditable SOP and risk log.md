---
id: "PM-OPS-CADENCE"
type: "playbook"
domain: "Operations and governance"
module: "M08"
evidence_id: "E08"
kpi_ids: ["K08a", "K08b", "K08c"]
aliases: ["E08", "WBR MBR cadence", "SOP control matrix", "CAPA bridge", "Part D R9 bridge", "risk and decision log"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "P-ASQ-PDCA", "S-CTOD"]
requires: ["[[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices]]", "[[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]"]
constrains: ["[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]", "[[10_Knowledge/Define a usable supplier performance measure]]"]
uses_input: ["[[20_Playbooks_and_Tools/Delegate work with a skills matrix, checkpoints, and coaching log]]", "[[30_Cases/M07-M09 cross-functional trade-off, SOP control, and AI verification gate]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]", "[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---

# Run WBR and MBR cadences with an auditable SOP and risk log

Build deliverable `E08` to stabilize recurring operations, verify controls, and run structured root-cause reviews. This playbook also prepares the operating cadence for **Procurement Part D `R9`** supplier scorecards, CAPA reviews, and continuity drills. [[40_Sources/S-MGMT-V3#M08-Cadence|S-MGMT-V3 · M08 · L1135–L1209]] · [[40_Sources/S-CTOD|S-CTOD]]

## Required field blueprint (`E08`)

Follow both `E08` blueprints in `Template_Fields_V3.csv` (`FIELD_BLUEPRINT_ONLY_NOT_FORMULA_WORKBOOK`):

| Blueprint | Required fields |
| --- | --- |
| SOP and Control Matrix | `Process`, `Trigger`, `Input`, `Step`, `Decision Rule`, `Role`, `Authority`, `Risk`, `Control`, `Evidence`, `Frequency`, `Exception`, `Approval`, `Version`, `Test`, `Handover` |
| Improvement, Risk, and Decision Log | `Problem`, `Baseline`, `Options`, `Expected Benefit`, `Guardrails`, `Resources`, `Milestone`, `Risk`, `Trigger`, `Contingency`, `Owner`, `Decision`, `Action`, `Due Date`, `Actual Effect`, `Limit`, `Review` |

## Work through it

1. Document the trigger, inputs, decision rules, RACI authority, and failure control before automating any step.
2. Run **WBR** weekly to review `K01`–`K03`, `K05`–`K08`, near-expiry stock, service misses, and open supplier holds.
3. Run **MBR** monthly to review `K04`, `K09` budget variance bridges, `K10` forecast bias, `K11`–`K12`, and recurring risks.
4. Use Five Whys to form root-cause hypotheses, test them against source records, and run one scoped PDCA cycle. [[40_Sources/P-ASQ-PDCA|P-ASQ-PDCA]]
5. Run periodic continuity drills (supplier delay, cold-room failure, missing staff) and record closure evidence.
6. Carry verified supplier metrics, open exceptions, and owners directly into the `C-to-D` operating handover and planned `R9` supplier reviews.

## Check the result

Check `K08a`, `K08b`, and `K08c` on every refresh so zero net variance never hides unmatched records. Confirm that every CAPA or improvement row records a baseline, owner, due date, and actual post-change measurement.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices|Turn recurring work into auditable SOPs, RACI, and control matrices]] · [[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills|Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]
- **Constrains:** [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]] · [[10_Knowledge/Define a usable supplier performance measure|Define a usable supplier performance measure]]
- **Uses input:** [[20_Playbooks_and_Tools/Delegate work with a skills matrix, checkpoints, and coaching log|Delegate work with a skills matrix, checkpoints, and coaching log]] · [[30_Cases/M07-M09 cross-functional trade-off, SOP control, and AI verification gate|M07-M09 cross-functional trade-off, SOP control, and AI verification gate]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]] · [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]]
