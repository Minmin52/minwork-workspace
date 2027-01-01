---
id: "PM-G3-O2C-HANDOVER"
type: "playbook"
domain: "Distribution channels and Go-To-Market"
module: "MK06"
aliases: ["Gate G3 O2C handover", "bàn giao thương mại sang vận hành O2C", "GTM to procurements bridge"]
source_ids: ["P-MKT-09", "P-MKT-10", "S-MKT-ROADMAP", "S-MKT-METRICS"]
kpi_ids: ["MK-K05", "MK-K07", "MK-K08", "MK-K10", "MK-K11"]
deliverable_id: "MK-E06"
bridge_ids: ["M02", "M03", "M04", "M05", "M06"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]]"
  - "[[20_Playbooks_and_Tools/Evaluate a trade discount proposal with price waterfall and volume hurdles]]"
  - "[[10_Knowledge/Design route-to-market channels and prevent channel conflict]]"
constrains: []
uses_input:
  - "[[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]]"
  - "[[30_Cases/B2B cold-chain QA service buying center and 120-day funding gap case]]"
produces: []
tags:
  - playbook
  - gate-g3
  - o2c-bridge
---

# Hand Over Commercial GTM Terms into Order-to-Cash Operations

Transfer approved commercial pricing, channel rebates, credit terms, and demand plans cleanly into `procurements` modules `M02` to `M06`.

## Handover Checklist

1. **To `M02` (Receivables and Cutoff):** Deliver signed net invoice prices, credit days (`DSO`), and off-invoice rebate accrual rules so `AR` snapshots match commercial agreements.
2. **To `M03` (13-Week Cash Forecast):** Deliver expected collection timing by channel (`7d` `GT` vs `45d` `MT`) and B2B upfront contract cash troughs (`MK-K09`).
3. **To `M04` (Unit Economics and Flexed Budget):** Deliver `Pocket Contribution` baselines (`MK-K07`) and channel `Cost-to-Serve` drivers for monthly price-volume-cost variance bridges.
4. **To `M05` (Inventory, Replenishment, and `OTIF`):** Deliver bottoms-up channel volume schedules (`MK-K01`), minimum delivery `On-Time Shipment` thresholds (`MK-K10`), and pack accuracy rules (`MK-K11`).
5. **To `M06` (`SP01` to `SP06` Assortment Gates):** Deliver segment pilot stop rules and intermediary margin checks (`MK-K08`) for scale, hold, or exit reviews.

## Related decisions and evidence

- **Requires:** [[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]] · [[20_Playbooks_and_Tools/Evaluate a trade discount proposal with price waterfall and volume hurdles]]
- **Channel Control:** [[10_Knowledge/Design route-to-market channels and prevent channel conflict]]
- **Cases:** [[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]] · [[30_Cases/B2B cold-chain QA service buying center and 120-day funding gap case]]
- **Sources:** [[40_Sources/P-MKT-09]] · [[40_Sources/P-MKT-10]] · [[40_Sources/S-MKT-ROADMAP]]


## Sibling Vault Handshakes (`sales`, `finance`, `business-library`)

- **To `sales` (`SL01` to `SL06`):** Supply bottoms-up `SOM`, list price, net invoice price, rebate rules, and `ADAMS` gate decisions ([Sales Knowledge Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)).
- **To `finance` (`FN01` to `FN06`):** Supply off-invoice rebate accruals (`VAS 521`) and implicit credit financing bridging economic pocket revenue (`17,621.38M VND`) to accounting net revenue (`17,750.88M VND`) ([Finance Knowledge Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)).
- **Federated Hub:** Browse all four SME domains in [Business Library](obsidian://open?vault=Business%20Library).
