---
id: "KS-PIPE-VEL"
type: "method"
domain: "Pipeline and forecasting"
module: "SL02"
case_id: ""
aliases: ["pipeline coverage", "sales velocity", "tốc độ bán hàng", "stage conversion", "MEDDPICC"]
source_ids: ["P-SLS-03", "S-SLS-METRICS"]
kpi_ids: ["SL-K01", "SL-K02", "SL-K03"]
deliverable_id: "SL-E02"
bridge_ids: ["MK03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Design sales roles coverage models and territory sizing]]"
uses_input:
  - "[[40_Sources/P-SLS-03]]"
  - "[[40_Sources/S-SLS-METRICS]]"
produces:
  - "[[10_Knowledge/Run consultative B2B deals and milestone deposit terms]]"
tags:
  - sl02
  - method
---

# Manage Pipeline Stages, Qualification, and Sales Velocity

Convert qualified accounts into predictable bookings using stage exit evidence, coverage ratios, and cycle-time velocity.

## Key Controls

- Track linked KPIs: `SL-K01`, `SL-K02`, `SL-K03`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Design sales roles coverage models and territory sizing]]
- **Uses Input:** [[40_Sources/P-SLS-03]] · [[40_Sources/S-SLS-METRICS]]
- **Produces:** [[10_Knowledge/Run consultative B2B deals and milestone deposit terms]]
