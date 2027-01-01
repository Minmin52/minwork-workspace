---
id: "CM-VN-DAIRY-GTM"
type: "case"
domain: "Physical goods distribution GTM"
module: "Cross-functional"
case_id: "CASE-VN-DAIRY-GTM-01"
aliases: ["Vietnam chilled dairy GTM case", "case sữa lạnh GT MT HoReCa", "higher volume lower profit channel trap"]
source_ids: ["P-MKT-03", "P-MKT-05", "P-MKT-08", "P-MKT-09", "P-MKT-10", "S-MKT-VAL"]
kpi_ids: ["MK-K01", "MK-K03", "MK-K05", "MK-K06", "MK-K07", "MK-K08", "MK-K10"]
deliverable_id: "MK-E06"
bridge_ids: ["M02", "M03", "M04", "M05", "M06"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]]"
  - "[[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]"
  - "[[10_Knowledge/Design route-to-market channels and prevent channel conflict]]"
constrains:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
uses_input:
  - "[[40_Sources/S-MKT-VAL]]"
produces:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
tags:
  - case
  - simulated
  - goods
---

# Vietnam Chilled Dairy GT Versus MT and HoReCa Route-to-Market Case

> [!important] Simulation Label
> Dataset `Sources/02_Cases/CASE_VN_DAIRY_GTM_01_Dataset.csv` and validation rows `MK-VAL02` to `MK-VAL08` are `[SIMULATED]`. They connect upstream to `CASE-VN-DAIRY-01` in `procurements`.

## Verified Findings (`[SIMULATED]`)

1. **Pocket-Price Distortion (`MK-VAL05`):** At a `420,000 VND` list price, `GT` retains `377,259 VND` pocket price (`89.82%`). `MT` retains `322,942 VND` (`76.89%`) after discounts, `12%` rebates, and `45-day` `DSO` financing.
2. **Higher-Volume, Lower-Profit Trap (`MK-VAL06`):** `MT` projects `21,000` annual cases versus `16,800` in `GT`. Still, `GT` earns `1,835,473,200 VND` pocket contribution (`28.96%`) versus `1,006,782,000 VND` in `MT` (`14.85%`).
3. **Unviable Buyer Concession (`MK-VAL07`):** An extra `5%` `MT` rebate (`-21,000 VND/case`) cuts unit pocket contribution to `26,942 VND`. Break-even demands a `77.95%` volume lift, exceeding the `15%` buyer promise.
4. **Gate `G1` Operational Hold on `HoReCa` (`MK-VAL03`):** `HoReCa` earns a `31.26%` pocket margin, but `89%` cold-chain `On-Time Shipment` (`MK-K10`) misses the `95%` `SLA`. Hold full launch until `M05` dispatch improves.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]] · [[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]] · [[10_Knowledge/Design route-to-market channels and prevent channel conflict]]
- **Gate Playbooks:** [[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]] · [[20_Playbooks_and_Tools/Evaluate a trade discount proposal with price waterfall and volume hurdles]]
- **Handover Playbook:** [[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]
- **Sources:** [[40_Sources/S-MKT-VAL]] · [[40_Sources/P-MKT-09]] · [[40_Sources/P-MKT-10]]
