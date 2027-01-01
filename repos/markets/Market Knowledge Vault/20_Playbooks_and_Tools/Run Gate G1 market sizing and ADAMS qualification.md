---
id: "PM-G1-SEGMENT-GATE"
type: "playbook"
domain: "Market sizing and segmentation"
module: "MK03"
aliases: ["Gate G1 segment screen", "kiểm định phân khúc G1", "ADAMS gate playbook"]
source_ids: ["P-MKT-01", "P-MKT-04", "P-MKT-05", "S-MKT-METRICS"]
kpi_ids: ["MK-K01", "MK-K03", "MK-K12"]
deliverable_id: "MK-E03"
bridge_ids: ["M05", "M06"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Scan macro PESTLE shifts and competition-law boundaries]]"
  - "[[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]]"
constrains:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
uses_input:
  - "[[40_Sources/S-MKT-METRICS]]"
  - "[[40_Sources/S-MKT-VAL]]"
produces:
  - "[[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]]"
tags:
  - playbook
  - gate-g1
---

# Run Gate G1 Market Sizing and ADAMS Qualification

Approve or block a candidate customer segment before you commit sales headcount, inventory, or promotional spend.

## Procedure

1. List mandatory regulatory, licensing, and competition-law limits from `MK01` (`P-MKT-01`, `P-MKT-03`).
2. Record the exact bottoms-up denominator for `MK-K01` (`SOM`): reachable account count, expected win rate, annual units per account, and net pocket price.
3. Reject any sizing brief that derives `SOM` as an arbitrary percentage of a macro industry headline.
4. Score all five `ADAMS` gates (`MK-K03`, `P-MKT-05`). Require `5/5` passed gates with documented operational evidence.
5. Compare monthly `SOM` run-rate units against `Commercial Break-Even Units` (`MK-K12`) and `M05` operational capacity (`MK-VAL03`, `MK-VAL10`).
6. Record decision status: `APPROVE_PILOT`, `HOLD_FOR_SLA_FIX`, or `REJECT_SEGMENT`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Scan macro PESTLE shifts and competition-law boundaries]] · [[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]]
- **Constrains:** [[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]
- **Cases:** [[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]]
- **Sources:** [[40_Sources/P-MKT-04]] · [[40_Sources/P-MKT-05]] · [[40_Sources/S-MKT-METRICS]]
