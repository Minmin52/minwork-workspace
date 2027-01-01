---
id: "KM-IND-STRUCT"
type: "method"
domain: "Industry and competition"
module: "MK02"
aliases: ["market structure", "cấu trúc ngành", "monopolistic competition", "oligopoly price war", "CR3 concentration", "bẫy chiến tranh giá"]
source_ids: ["P-MKT-02", "P-MKT-03", "P-MKT-04", "S-MKT-METRICS"]
kpi_ids: ["MK-K02"]
deliverable_id: "MK-E02"
bridge_ids: ["R4", "M10"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Scan macro PESTLE shifts and competition-law boundaries]]"
constrains:
  - "[[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]"
uses_input:
  - "[[40_Sources/P-MKT-02]]"
  - "[[40_Sources/P-MKT-03]]"
produces:
  - "[[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]]"
tags:
  - mk02
  - competition
---

# Classify Market Structure, Differentiation, and Price-War Traps

Identify industry concentration and differentiation durability before you set prices or commit expansion capital.

## Core Method

1. Measure `Top-3 Competitor Concentration Ratio` (`MK-K02`, `CR3`) inside the target Serviceable Available Market (`SAM`).
2. Distinguish two common SME market structures:
   - **Monopolistic competition (`P-MKT-02`):** Many rivals sell differentiated offers across physical specs, location, service `SLA`, or brand habit. Low entry barriers let imitators enter and erode short-run economic profits over time.
   - **Oligopoly (`P-MKT-03`, `CR3 >= 60%`):** Few large rivals hold most industry volume behind scale or brand barriers. Under kinked-demand rivalry, incumbents match price cuts immediately while ignoring price increases.
3. Benchmark direct and indirect competitors across segment focus, price tier, channel reach, and switching barriers (`P-MKT-04`).

> [!note] Strategic Consequence
> In an oligopoly (`MK-VAL01`), an unhedged list-price cut fails to expand market share. Rivals match the cut and compress the entire profit pool.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Scan macro PESTLE shifts and competition-law boundaries]]
- **Constrains:** [[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]
- **Produces:** [[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]]
- **Sources:** [[40_Sources/P-MKT-02]] · [[40_Sources/P-MKT-03]] · [[40_Sources/P-MKT-04]] · [[40_Sources/S-MKT-METRICS]]
