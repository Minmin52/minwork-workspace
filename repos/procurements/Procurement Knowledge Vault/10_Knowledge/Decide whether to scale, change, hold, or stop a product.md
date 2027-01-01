---
id: "KM-SCALE-EXIT"
type: "control"
domain: "Product and category"
module: "M06"
aliases: ["quyết định mở rộng hay dừng sản phẩm", "SP06", "scale change hold stop", "exit plan"]
source_ids: ["S-MGMT-V3"]
requires: ["[[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts]]"]
constrains: ["[[10_Knowledge/Complete the sourcing plan before issuing the request]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
uses_input: ["[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]"]
produces: ["[[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices]]", "[[10_Knowledge/Translate operational evidence into a 90-day plan and business case]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Decide whether to scale, change, hold, or stop a product

Close every product pilot with an explicit, evidence-backed gate decision—**Scale, Change, Hold, or Stop**—and include a formal exit plan for remaining stock, open POs, AR tail, and customer communication whenever stopping. [[40_Sources/S-MGMT-V3#SP06|S-MGMT-V3 · M06 · SP06 · L1006–L1061]]

## Work through it

Test any Scale decision against next-batch overlapping Peak Funding, warehouse/delivery capacity, supplier continuity, and cannibalization of existing SKUs. For a Change decision, isolate the specific variable to adjust and set a new review date. For Hold or Stop, freeze replenishment immediately and assign owners to clear remaining inventory, payables, and receivables.

## Check the result

Record the decision, evidence status, residual obligations, and named approvers in the `E06.SP06` Decision & Exit log so failed or paused pilots do not leak working capital.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts|Design product pilots with stop rules and cohort maturity readouts]]
- **Constrains:** [[10_Knowledge/Complete the sourcing plan before issuing the request|Complete the sourcing plan before issuing the request]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Uses input:** [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]]
- **Produces:** [[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices|Turn recurring work into auditable SOPs, RACI, and control matrices]] · [[10_Knowledge/Translate operational evidence into a 90-day plan and business case|Translate operational evidence into a 90-day plan and business case]]
