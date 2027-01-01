---
id: "KM-MKT-ENV"
type: "method"
domain: "Business environment"
module: "MK01"
aliases: ["PESTLE scanning", "môi trường vĩ mô", "microenvironment 5M", "competition law boundary", "luật cạnh tranh"]
source_ids: ["P-MKT-01", "P-MKT-03", "S-MKT-ROADMAP"]
kpi_ids: ["MK-K02"]
deliverable_id: "MK-E01"
bridge_ids: ["R2", "M08"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires: []
constrains:
  - "[[10_Knowledge/Classify market structure differentiation and price-war traps]]"
  - "[[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]]"
uses_input:
  - "[[40_Sources/P-MKT-01]]"
  - "[[40_Sources/P-MKT-03]]"
produces:
  - "[[10_Knowledge/Classify market structure differentiation and price-war traps]]"
tags:
  - mk01
  - environment
---

# Scan Macro PESTLE Shifts and Competition-Law Boundaries

Separate internal resources that management controls from external forces that constrain demand, pricing, and legal conduct.

## Core Method

1. Audit internal readiness across the `5M` assets (`Minds`, `Minutes`, `Machinery`, `Materials`, `Money`) and operating culture (`P-MKT-01`).
2. Map the five task-environment actors: suppliers, market intermediaries, customers, competitors, and the public (`P-MKT-01`).
3. Translate `PESTLE` macro variables (`Political`, `Economic`, `Social`, `Technological`, `Legal`, `Environmental`) into specific commercial drivers:
   - High inflation cuts household real purchasing power and raises input cost volatility.
   - Interest rate spikes raise the financing cost of customer credit days (`DSO`).
   - Licensing, food-safety, or labeling rules define mandatory entry gates before first sale.

> [!warning] Hard Competition-Law Boundary
> Formal or informal agreements with rivals to fix prices, restrict output, or divide customer territories constitute illegal collusion (`P-MKT-03`). Reject any commercial tactic that coordinates pricing with competitors.

## Related decisions and evidence

- **Constrains:** [[10_Knowledge/Classify market structure differentiation and price-war traps]] · [[20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification]]
- **Sources:** [[40_Sources/P-MKT-01]] · [[40_Sources/P-MKT-03]] · [[40_Sources/S-MKT-ROADMAP]]
