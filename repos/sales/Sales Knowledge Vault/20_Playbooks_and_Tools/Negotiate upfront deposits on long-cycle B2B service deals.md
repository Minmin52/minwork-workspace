---
id: "PS-G2-DEPOSIT-DEAL"
type: "playbook"
domain: "B2B consultative selling"
module: "SL03"
case_id: ""
aliases: ["Gate G2 deposit negotiation", "đàm phán đặt cọc B2B", "buying center gate"]
source_ids: ["P-SLS-03", "P-SLS-04", "S-SLS-METRICS"]
kpi_ids: ["SL-K08", "SL-K09"]
deliverable_id: "SL-E03"
bridge_ids: ["MK05", "M03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Run consultative B2B deals and milestone deposit terms]]"
uses_input:
  - "[[40_Sources/P-SLS-03]]"
  - "[[40_Sources/P-SLS-04]]"
produces:
  - "[[30_Cases/B2B cold-chain QA service deposit and NRR cohort case]]"
tags:
  - sl03
  - playbook
---

# Negotiate Upfront Deposits on Long-Cycle B2B Service Deals

Secure a 30% signing deposit and engage at least 4 of 5 Buying Center roles before committing delivery staff.

## Key Controls

- Track linked KPIs: `SL-K08`, `SL-K09`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Run consultative B2B deals and milestone deposit terms]]
- **Uses Input:** [[40_Sources/P-SLS-03]] · [[40_Sources/P-SLS-04]]
- **Produces:** [[30_Cases/B2B cold-chain QA service deposit and NRR cohort case]]
