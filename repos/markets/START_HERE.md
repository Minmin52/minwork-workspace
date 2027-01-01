# Markets Repository Guide

Use this repo to study external business environments, market demand, competitive positioning, commercial pricing, and distribution channels (`MK01` to `MK06`). It serves both human learners (via `coach-studio` packages) and the Multi-Agent SME Harness (via `Market Knowledge Vault`).

## Study Sequence

1. Read [GOAL.md](GOAL.md) and [AGENTS.md](AGENTS.md) to understand scope rules, data labels, and cross-repo links to `procurements`.
2. Open [Roadmap_Market_and_Commercial_V1.md](Sources/00_Curriculum_Blueprint/Roadmap_Market_and_Commercial_V1.md) for the six-module sequence (`MK01` to `MK06`, 180 planned hours, gates `G1` to `G3`).
3. Inspect [Metric_Dictionary_V1.csv](Sources/00_Curriculum_Blueprint/Metric_Dictionary_V1.csv) and [Validation_Cases_V1.csv](Sources/00_Curriculum_Blueprint/Validation_Cases_V1.csv) for exact formulas, denominators, and `[SIMULATED]` test cases.
4. Complete [G1_Diagnostic_Learner.md](Learning/G1_Diagnostic_Learner.md), [G2_Diagnostic_Learner.md](Learning/G2_Diagnostic_Learner.md), and [G3_Diagnostic_Learner.md](Learning/G3_Diagnostic_Learner.md) and save your own attempt before any review session. Keep gates `G1`, `G2`, and `G3` marked `UNASSESSED` until an assessor grades real work.

## Repository Layout

| Folder | Role |
| --- | --- |
| `Sources/00_Curriculum_Blueprint/` | Canonical English roadmap, metric dictionary, and mathematically verified `[SIMULATED]` validation cases. |
| `Sources/01_Shared/` | [Master_Source_Register.csv](Sources/01_Shared/Master_Source_Register.csv) with verified public primary sources, dates, locators, and jurisdiction limits. |
| `Sources/02_Cases/` | Cross-model `[SIMULATED]` datasets for physical goods (`CASE-VN-DAIRY-GTM-01`) and B2B services (`CASE-B2B-SVC-GTM-01`). |
| `Learning/` | Learner-only briefs and diagnostic exercises. Assessor keys and private role cards stay outside learner folders. |
| `Market Knowledge Vault/` | Obsidian vault with notes, playbooks, cases, `.base` views, `.canvas` maps, `lookup.py`, and `70_Graphify` causal graph. |
| `Records/` | Delivery history, verification evidence, and `markitdown` conversion audit logs. |

## Cross-Repo Handshake with `procurements`

Commercial decisions in `markets` feed operational and financial controls in `D:\Workspace\repos\procurements`:

- Net invoice price, off-invoice rebates, and credit days connect to `M02` receivables cutoff and `M03` 13-week cash forecasts.
- Channel order size, delivery frequency, and service rules connect to `M04` cost-to-serve and `M05` replenishment planning (`L + R`).
- Segment validation and pilot cohort metrics connect to `M06` assortment gates (`SP01` to `SP06`) and `Part A` (`R2`) requirement specs.


## Cross-Repo Handshakes (`sales`, `finance`, `business-library`)

- **Sibling `sales` (`SL01` to `SL06`):** Consumes `SOM`, list/net price, rebate floors, and `ADAMS` gates for quota and commission governance.
- **Sibling `finance` (`FN01` to `FN06`):** Reconciles `1,346.94M VND` off-invoice rebates (`VAS 521`) and `129.50M VND` credit financing bridge against accounting net revenue (`17,750.88M VND`).
- **Hub `business-library`:** Indexes all `MK01` to `MK06` modules, KPIs, cases, and verified sources.
