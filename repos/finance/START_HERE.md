# Finance Repository Guide

Use this repository to study accrual accounting, costing, `FP&A`, treasury/`CCC`, `CapEx` (`NPV`/`IRR`), internal controls, and Vietnam SME tax/e-invoice rules (`FN01` to `FN06`).

## Study Sequence

1. Read [GOAL.md](GOAL.md) and [AGENTS.md](AGENTS.md) for scope rules, data labels, and jurisdiction limits.
2. Open [Roadmap_Corporate_Finance_and_Accounting_V1.md](Sources/00_Curriculum_Blueprint/Roadmap_Corporate_Finance_and_Accounting_V1.md) for `FN01` to `FN06` (180 planned hours, gates `G1` to `G3`).
3. Inspect [Metric_Dictionary_V1.csv](Sources/00_Curriculum_Blueprint/Metric_Dictionary_V1.csv) and [Validation_Cases_V1.csv](Sources/00_Curriculum_Blueprint/Validation_Cases_V1.csv) for exact formulas and `[SIMULATED]` checks.
4. Complete learner diagnostics in [Learning/START_HERE.md](Learning/START_HERE.md) and save your attempts before review. Keep gates `G1` to `G3` marked `UNASSESSED`.

## Repository Layout

| Folder | Role |
| --- | --- |
| `Sources/00_Curriculum_Blueprint/` | Canonical English roadmap, metric dictionary, and verified `[SIMULATED]` validation cases. |
| `Sources/01_Shared/` | [Master_Source_Register.csv](Sources/01_Shared/Master_Source_Register.csv) with verified public references and Vietnam statutory pointers. |
| `Sources/02_Cases/` | Reconciled `[SIMULATED]` financial datasets (`CASE-VN-DAIRY-FIN-01`, `CASE-B2B-SVC-FIN-01`). |
| `Learning/` | Learner-only briefs for gates `G1`, `G2`, and `G3`. |
| `Finance Knowledge Vault/` | Obsidian vault with notes, playbooks, cases, `.base` views, `.canvas` maps, `lookup.py`, and `70_Graphify` graph. |
| `Records/` | Delivery history and deterministic verification reports. |

## Cross-Repo Handshakes

- **Upstream `markets` (`MK05`):** List/net invoice price, off-invoice rebates, and implicit credit-term financing bridge.
- **Upstream `sales` (`SL03` to `SL06`):** Margin-protected commissions, upfront deposits, `CAC`, and `NRR` cohorts.
- **Upstream `procurements` (`M01` to `M06`):** `AR`/`AP` ledgers, `FEFO` inventory days, `CTS`, and 13-week cash forecast.
- **Hub `business-library`:** Indexes all `FN01` to `FN06` modules, KPIs, playbooks, cases, and verified sources.
