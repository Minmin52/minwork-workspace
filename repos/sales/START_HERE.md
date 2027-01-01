# Sales Repository Guide

Use this repository to study revenue architecture, territory sizing, pipeline velocity, consultative B2B deals, key account management, margin-protected commissions, and customer retention (`SL01` to `SL06`).

## Study Sequence

1. Read [GOAL.md](GOAL.md) and [AGENTS.md](AGENTS.md) for scope rules, data labels, and cross-repo handshakes.
2. Open [Roadmap_Sales_and_Revenue_V1.md](Sources/00_Curriculum_Blueprint/Roadmap_Sales_and_Revenue_V1.md) for the six-module sequence (`SL01` to `SL06`, 180 planned hours, gates `G1` to `G3`).
3. Inspect [Metric_Dictionary_V1.csv](Sources/00_Curriculum_Blueprint/Metric_Dictionary_V1.csv) and [Validation_Cases_V1.csv](Sources/00_Curriculum_Blueprint/Validation_Cases_V1.csv) for exact formulas and `[SIMULATED]` checks.
4. Complete learner diagnostics in [Learning/START_HERE.md](Learning/START_HERE.md) and save your attempts before review. Keep gates `G1` to `G3` marked `UNASSESSED`.

## Repository Layout

| Folder | Role |
| --- | --- |
| `Sources/00_Curriculum_Blueprint/` | Canonical English roadmap, metric dictionary, and verified `[SIMULATED]` validation cases. |
| `Sources/01_Shared/` | [Master_Source_Register.csv](Sources/01_Shared/Master_Source_Register.csv) with verified public references and Vietnam legal limits. |
| `Sources/02_Cases/` | Cross-repo reconciled `[SIMULATED]` datasets (`CASE-VN-DAIRY-SALES-01`, `CASE-B2B-SVC-SALES-01`). |
| `Learning/` | Learner-only briefs for gates `G1`, `G2`, and `G3`. Solutions stay outside learner paths. |
| `Sales Knowledge Vault/` | Obsidian vault with notes, playbooks, cases, `.base` views, `.canvas` maps, `lookup.py`, and `70_Graphify` graph. |
| `Records/` | Delivery history and deterministic verification reports. |

## Cross-Repo Handshakes

- **Upstream `markets` (`MK03` to `MK06`):** Supplies bottoms-up `SOM`, list price, net invoice price, rebate rules, and `ADAMS` gate status.
- **Downstream `procurements` (`M02`, `M03`, `M05`):** Receives signed orders, upfront mobilization deposits, credit terms, and `S&OP` demand commits.
- **Downstream `finance` (`FN01` to `FN06`):** Receives commission accruals, `CAC` spend, trade promotion claims, and `NRR` renewal cohorts.
- **Hub `business-library`:** Indexes all `SL01` to `SL06` modules, KPIs, playbooks, cases, and verified sources with `obsidian://` deep links.
