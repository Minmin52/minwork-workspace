---
id: "KM-SOM-ADAMS"
type: "method"
domain: "Market sizing and segmentation"
module: "MK03"
aliases: ["TAM SAM SOM", "quy mô thị trường", "ADAMS segmentation", "phân khúc khách hàng", "bottoms-up sizing"]
source_ids: ["P-MKT-04", "P-MKT-05", "S-MKT-METRICS"]
kpi_ids: ["MK-K01", "MK-K03"]
deliverable_id: "MK-E03"
bridge_ids: ["M05", "M06"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Classify market structure differentiation and price-war traps]]"
constrains:
  - "[[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]]"
uses_input:
  - "[[40_Sources/P-MKT-04]]"
  - "[[40_Sources/P-MKT-05]]"
produces:
  - "[[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]]"
  - "[[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]]"
tags:
  - mk03
  - segmentation
---

# Size Bottoms-Up SOM and Qualify Segments with ADAMS

Replace top-down market-share guesses with auditable account counts, pocket prices, and five mandatory segmentation gates.

## Core Method

1. Combine secondary industry statistics with primary customer interviews or field observation (`P-MKT-04`).
2. Compute `Bottoms-Up SOM` (`MK-K01`) as:
   `Reachable_Target_Accounts * Expected_Win_Rate * Annual_Units_Per_Account * Net_Pocket_Price`.
   Use `Net_Pocket_Price` rather than headline list price so trade discounts do not inflate revenue projections (`MK-VAL02`).
3. Test each candidate segment against all five `ADAMS` criteria (`P-MKT-05`, `MK-K03`):
   - **Accessible:** Reachable within current channel capability and budget.
   - **Differentiable:** Internally similar in needs, externally distinct in response.
   - **Actionable:** Executable with current operational `SLA` and capacity (`MK-VAL03`).
   - **Measurable:** Quantifiable in buyer count and purchase volume.
   - **Substantial:** Large enough to clear fixed `GTM` break-even costs.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Classify market structure differentiation and price-war traps]]
- **Produces:** [[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]] · [[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]]
- **Cases:** [[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]]
- **Sources:** [[40_Sources/P-MKT-04]] · [[40_Sources/P-MKT-05]] · [[40_Sources/S-MKT-METRICS]]
