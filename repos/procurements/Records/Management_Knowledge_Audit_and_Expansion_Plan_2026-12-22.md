# Management Knowledge Audit and Part D/E Expansion Plan

**Date:** 2026-12-22
**Scope:** `Management/Current/` (Operations Manager Roadmap V3), `Management/Archive/` (V1 and V2), `Management/Tools/` (Editable Visual Map and Career Report), `Integration_Demo_P2P_O2C/` (P2P-to-O2C theory demo and `CASE-VN-DAIRY-01`), and `Procurement Knowledge Vault` (`2026-12-22` unified revision).
**Language:** English (ASD-STE100 structural rules). All `VAL01`–`VAL23` and `CASE-VN-DAIRY-01` records are **SIMULATED**.

## 1. Executive Summary

Operations Manager Roadmap V3 covers **10 modules (`M01`–`M10`)**, **28 weeks**, **336 planned hours** (including **72 hours** for Product `SP01`–`SP06`), **14 KPI rows (`K01`–`K12`)**, **18 template blueprints (`E01`–`E10`)**, **23 validation cases (`VAL01`–`VAL23`)**, **11 readiness areas (`R01`–`R11`)**, **6 role references (`J01`–`J06`)**, and **44 selected sources (`S01`–`S44`)**.

This audit verifies that the 22 December draft inside `Procurement Knowledge Vault` already covers all 22 core concepts (`KM-*`), 7 playbooks/tools (`E02`–`E06`, `E09`, `E10`), and 5 case syntheses (`M02`, `M04`, `M05`, `M06`). The audit identified five actionable gaps, which the unified vault build closes immediately:

1. **Missing `E01`, `E07`, and `E08` playbooks:** Added `PM-FIN-READOUT`, `PM-TEAM-COACH`, and `PM-OPS-CADENCE` with exact `Template_Fields_V3.csv` field checklists.
2. **Missing `M07`–`M10` governance and role-fit cases:** Added `CM-OPS-GOVERNANCE` (`M07`–`M09` trade-offs, SOP control, and `E09` AI test gate) and `CM-ROLE-BENCHMARK` (`R01`–`R11`, `J01`–`J06`, and Career Report caveats).
3. **Unpromoted P2P–O2C operational bridges:** Promoted `CASE-VN-DAIRY-01` (`CM-VN-DAIRY-01` + `CASE_VN_DAIRY_01_Dataset.csv`), `PM-MOQ-DISCOUNT`, and `PM-COLD-HOLD` from `Integration_Demo_P2P_O2C/` while preserving the demo folder read-only.
4. **Missing primary public-source records:** Registered 10 primary pointer records (`P-ACCA-FLEX`, `P-LOG-FEFO`, `P-FAO-GHP`, `P-IFRS-IAS2`, `P-MIT-INV`, `P-OPENSTAX-COST`, `P-NIST-AI`, `P-CMI-STD`, `P-CIPD-PERF`, `P-ASQ-PDCA`) in `40_Sources/`.
5. **Schema drift and 28 Nov health findings:** Unified YAML relation keys (`requires`, `constrains`, `uses_input`, `produces`), resolved all 6 findings from `Records/Procurement_Knowledge_Vault_Health_2026-11-28.md`, and rebuilt a hybrid directed Graphify graph synced with `00_Indexes/lookup.py`.

## 2. Complete Coverage and Gap Matrix (`M01`–`M10`, `E01`–`E10`, `K01`–`K12`, `VAL01`–`VAL23`)

### 2.1 Modules and Deliverables (`M01`–`M10` / `E01`–`E10`)

| Module | Weeks / Hours | Deliverable | 22 Dec Draft Notes | Added in Unified Build | Procurement Link (`A–C` / Planned `D–E`) |
| --- | --- | --- | --- | --- | --- |
| **M01 · Financial Foundations** | W1 / 12h | `E01` Financial Readout | `KM-FIN-STATEMENTS` | `PM-FIN-READOUT` (`E01`) | `L01`–`L03` |
| **M02 · Data & Receivables** | W2–W4 / 36h | `E02` Reconciled AR Pack | `KM-DATA-GRAIN`, `KM-AR-CUTOFF`, `KM-RECON-CONTROLS`, `DM-AR-BASELINE`, `CM-AR-RECON` | Unified YAML & `K08` link to cold-chain hold | `L04`, `B01`–`B03` |
| **M03 · Cash Flow & Working Capital** | W5–W6 / 24h | `E03` Cash Decision Pack | `KM-CASH-FORECAST`, `KM-WORKING-CAPITAL`, `K-OPERATIONS-CASH`, `DM-CASH-REVIEW` | `CCC = DIO + DSO - DPO` bridge to `CM-VN-DAIRY-01` | `L03`, `B07` → planned `R10` |
| **M04 · Unit Economics & Budget** | W7–W9 / 36h | `E04` Budget Review Pack | `KM-UNIT-ECONOMICS`, `KM-BUDGET-BRIDGE`, `DM-BUDGET-REVIEW`, `CM-BUDGET-BRIDGE` | Flexed budget purchase price variance bridge (`CM-VN-DAIRY-01`) | `B04`–`B08` → planned `R11` |
| **M05 · Inventory, Capacity & Service** | W10–W12 / 36h | `E05` Integrated Operating Plan | `KM-PERISHABLE-FEFO`, `KM-REPLENISHMENT`, `KM-CAPACITY-OTIF`, `K-FOOD-SUPPLY`, `DM-OPS-PLAN`, `CM-REPLENISH-CAP` | `PM-MOQ-DISCOUNT`, `PM-COLD-HOLD`, `CM-VN-DAIRY-01`, `CASE_VN_DAIRY_01_Dataset.csv` | `L14`–`L15`, `B10`, `B12`, `B15`, `C17` → planned `R10` |
| **M06 · Product & Category (`SP01`–`SP06`)** | W13–W18 / 72h | `E06` Product Decision Pack | `KM-ASSORTMENT`, `KM-PRODUCT-PROP`, `KM-BATCH-CASH`, `KM-PILOT-COHORT`, `KM-SCALE-EXIT`, `DM-PRODUCT-GATE`, `CM-PRODUCT-BATCH`, `CM-COHORT-ATTRIB` | Linked `PM-MOQ-DISCOUNT` & `P-OPENSTAX-COST` / `P-IFRS-IAS2` | `L11`–`L15`, `B03`–`B23` → planned `R11` |
| **M07 · People & Cross-functional** | W19–W21 / 36h | `E07` Team Management Pack | `KM-DELEGATION`, `KM-COACHING-PERF`, `KM-CROSS-FUNC` | `PM-TEAM-COACH` (`E07`), `CM-OPS-GOVERNANCE`, `P-CMI-STD`, `P-CIPD-PERF` | `L06`, `L11`, `B08`, `B23` |
| **M08 · Operating System & Controls** | W22–W24 / 36h | `E08` Controlled Workflow | `KM-SOP-CONTROLS`, `KM-PDCA-CADENCE` | `PM-OPS-CADENCE` (`E08`), `CM-OPS-GOVERNANCE`, `P-ASQ-PDCA` | `L05`–`L10`, `B12`–`B16`, `B23`, `C13`–`C20` → **planned `R9`** |
| **M09 · Excel, ERP & Applied AI** | W25–W26 / 24h | `E09` Tested Assistant | `K-AI-AP`, `TM-EXCEL-ERP-CTRL` | `CM-OPS-GOVERNANCE` (`E09` held-out test), `P-NIST-AI` | `L04`, `L09`–`L10`, `S-AI-AP` → planned `R11` |
| **M10 · Strategy & Manager Portfolio** | W27–W28 / 24h | `E10` Manager Evidence Pack | `KM-STRATEGY-EXEC`, `TM-MANAGER-PORTFOLIO` | `CM-ROLE-BENCHMARK` (`R01`–`R11`, `J01`–`J06`, Career Report) | `B08`, `B23`, `C20` → **planned `R12`** |

### 2.2 KPI Coverage (`K01`–`K12`, 14 Rows in `Metric_Dictionary_V3.csv`)

| KPI ID | Metric Name | Grain | Primary Vault Note | Playbook / Case Evidence |
| --- | --- | --- | --- | --- |
| `K01` | Overdue Receivables | Invoice at Cutoff | `KM-AR-CUTOFF` | `DM-AR-BASELINE`, `CM-AR-RECON` |
| `K02` | Unallocated Cash | Receipt at Cutoff | `KM-AR-CUTOFF` | `DM-AR-BASELINE`, `CM-AR-RECON` |
| `K03` | Forecast Closing Cash | Cash event / day / week | `KM-CASH-FORECAST` | `DM-CASH-REVIEW`, `CM-PRODUCT-BATCH`, `CM-VN-DAIRY-01` |
| `K04` | Product/Batch Contribution Margin | SKU / channel / batch | `KM-UNIT-ECONOMICS` | `DM-BUDGET-REVIEW`, `DM-PRODUCT-GATE`, `CM-VN-DAIRY-01` |
| `K05` | Recognised Scrap/Loss Value | SKU-lot loss event | `KM-PERISHABLE-FEFO` | `PM-MOQ-DISCOUNT`, `CM-VN-DAIRY-01` |
| `K06` | At-risk Near-expiry Inventory | SKU-lot-location at Cutoff | `KM-PERISHABLE-FEFO` | `DM-OPS-PLAN`, `PM-MOQ-DISCOUNT`, `CM-VN-DAIRY-01` |
| `K07` | OTIF | Order due in window | `KM-CAPACITY-OTIF` | `DM-OPS-PLAN`, `CM-REPLENISH-CAP` |
| `K08a` | Net Reconciliation Variance | Approved matching key | `KM-RECON-CONTROLS` | `DM-AR-BASELINE`, `PM-OPS-CADENCE`, `PM-COLD-HOLD`, `CM-AR-RECON` |
| `K08b` | Unmatched Record Count | Approved matching key | `KM-RECON-CONTROLS` | `DM-AR-BASELINE`, `PM-OPS-CADENCE`, `PM-COLD-HOLD`, `CM-VN-DAIRY-01` |
| `K08c` | Sum of Absolute Reconciliation Variances | Approved matching key | `KM-RECON-CONTROLS` | `DM-AR-BASELINE`, `PM-OPS-CADENCE`, `PM-COLD-HOLD`, `CM-AR-RECON` |
| `K09` | Budget Profit Variance & Bridge | Cost centre / SKU / month | `KM-BUDGET-BRIDGE` | `DM-BUDGET-REVIEW`, `CM-BUDGET-BRIDGE`, `CM-VN-DAIRY-01` |
| `K10` | Forecast WAPE & Bias | SKU / base unit / day | `KM-REPLENISHMENT` | `DM-OPS-PLAN`, `CM-REPLENISH-CAP` |
| `K11` | Capacity Load | Process / qualified resource / shift | `KM-CAPACITY-OTIF` | `DM-OPS-PLAN`, `PM-TEAM-COACH`, `CM-REPLENISH-CAP` |
| `K12` | Independent Task Readiness | Person-task pair at review date | `KM-DELEGATION` | `PM-TEAM-COACH`, `CM-OPS-GOVERNANCE` |

### 2.3 Validation Cases (`VAL01`–`VAL23`)

All 23 simulated cases in `Validation_Cases_V3.csv` pass recalculation and link to concrete vault notes:

- `VAL01` (Profit/cash/balance bridge) → `KM-FIN-STATEMENTS`, `PM-FIN-READOUT`, `CM-BUDGET-BRIDGE`
- `VAL02` (Perishable batch cost conservation) → `KM-UNIT-ECONOMICS`, `CM-BUDGET-BRIDGE`, `CM-VN-DAIRY-01`
- `VAL03`–`VAL10`, `VAL21`–`VAL22` (AR cutoff, unallocated cash, future allocation, duplicate keys, net-zero trap, M:M join inflation, unknown due date, invalid refund rejection) → `KM-DATA-GRAIN`, `KM-AR-CUTOFF`, `KM-RECON-CONTROLS`, `DM-AR-BASELINE`, `CM-AR-RECON`
- `VAL11`, `VAL18` (Flexed budget variance bridge, weighted margin vs naive mean) → `KM-BUDGET-BRIDGE`, `DM-BUDGET-REVIEW`, `CM-BUDGET-BRIDGE`
- `VAL12`, `VAL13` (Periodic-review protection period `L + R = 9`, capacity load `20/18h`) → `KM-REPLENISHMENT`, `KM-CAPACITY-OTIF`, `DM-OPS-PLAN`, `CM-REPLENISH-CAP`
- `VAL14`–`VAL17`, `VAL23` (One-batch profit vs two-batch Peak Funding gap, unsold inventory vs scrap, receipt delay invariance, intra-week daily trough) → `KM-BATCH-CASH`, `KM-CASH-FORECAST`, `CM-PRODUCT-BATCH`
- `VAL19`–`VAL20` (Cohort maturity denominator, invoice cash attribution conservation) → `KM-PILOT-COHORT`, `CM-COHORT-ATTRIB`

### 2.4 Readiness Areas (`R01`–`R11`) and Role Evidence (`J01`–`J06`)

All 11 readiness rows (`Manager_Readiness_Matrix_V3.csv`) and 6 role references (`Role_Requirements_V3.csv`) are now synthesized in `CM-ROLE-BENCHMARK` (`30_Cases/M10 Vietnam Operations Manager readiness and JD evidence benchmark.md`) and `TM-MANAGER-PORTFOLIO`. No self-reported experience is treated as independently assessed competence.

### 2.5 Selected Sources (`S01`–`S44`)

`S-MGMT-SOURCES` indexes `Selected_Sources_V3.csv` (`S01`–`S44`). Ten high-impact primary sources now also have dedicated pointer notes in `40_Sources/`:

| Source Record | Maps to `Selected_Sources_V3.csv` | Primary Vault Role |
| --- | --- | --- |
| `P-ACCA-WC` (existing) | `S02` | Working capital & cash operating cycle |
| `P-ACCA-FLEX` (new) | `S33` | Flexible vs flexed budgets and variance bridge |
| `P-OPENSTAX-COST` (new) | `S04`, `S05`, `S28` | Break-even, relevant costs, keep-or-discontinue decisions |
| `P-LOG-FEFO` (new) | `S15` | Food storage guidelines, batch/expiry, eligible FEFO |
| `P-FAO-GHP` (new) | `S36` | GHP/HACCP operational control, traceability, mock recall |
| `P-IFRS-IAS2` (new) | `S37` | Inventory cost, NRV, scrap loss vs ending stock |
| `P-MIT-INV` (new) | `S34`, `S35` | Inventory position, review policies, protection period `L + R` |
| `P-NIST-AI` (new) | `S22` | Confabulation risk, verification, human review for GenAI |
| `P-CMI-STD` (new) | `S29`, `S30` | Middle manager capability areas, resource/risk/change |
| `P-CIPD-PERF` (new) | `S32` | Five elements of good performance diagnostic checklist |
| `P-ASQ-PDCA` (new) | `S17`, `S18` | PDCA cycle and Five Whys root-cause hypotheses |

Remaining `S01`–`S44` sources remain cataloged in `Selected_Sources_V3.csv` (`S-MGMT-SOURCES`) and can be promoted to standalone `40_Sources/P-*.md` records on demand when a specific lesson or Part D/E deliverable cites them directly.

## 3. Reconciliation of V1, V2, and `Management/Tools/`

| Artifact | Status | Key Findings Retained or Caveated |
| --- | --- | --- |
| `Management/Archive/Management_Roadmap_2026-11-09/` (`V1`, 16w/192h) | **Superseded Archive** | Introduced core egg/dairy data, AR, FEFO, and cash controls. All 42 V1/V2 sections were audited in `V2_Audit_Register.csv`. Key Vietnam egg/dairy perishable rules (`FEFO`, lot/expiry, temperature awareness, `Quality Hold`) remain preserved in `KM-PERISHABLE-FEFO`, `K-FOOD-SUPPLY`, and `CM-VN-DAIRY-01`. |
| `Management/Archive/Management_Roadmap_V2_Product_Cash_2026-11-09/` (`V2`, 20w/240h) | **Superseded Archive** | Added the 72-hour `SP01`–`SP06` product/category track and one-batch/two-batch raw CSV cases. V3 retained those 72 hours, corrected the naive lead-time-only replenishment rule (adding review period `R`), clarified net-zero variance traps (`K08b`/`K08c`), and separated ending inventory from scrap (`VAL16`). |
| `Management/Tools/.../Operations_Manager_Visual_Map_V3_Editable.xlsx` | **Active Reference Tool** | Single-sheet visual map without formulas. It is not an operational calculation workbook. |
| `Management/Tools/.../Report_Co_hoi_viec_lam_Operations_Manager_2026-11-11.pdf` | **Active Career Reference** | Researched 11 Nov 2026 (`21` pages, `J01`–`J17` Vietnam food/FMCG job sample, NSO/ADB/Adecco/ILO context). Confirms roadmap fit for Distribution Operations, Warehouse, Planning, and Category roles while warning that job titles do not verify company scale (`50–200` staff / `50–300B VND`), salary bands are not directly comparable, and hours studied never replace verified experience, English, or ERP/WMS proof. |

**Note on `Sources/` line endings:** During verification on 22 December 2026, `Sources/` and `Management/` showed zero uncommitted changes against Git `HEAD`. Twenty-two files differed from older Google Drive `Source_Index.jsonl` hashes purely due to CRLF/LF normalization (`core.autocrlf=true`), and 18 files (`S-B24`, `S-C04`–`S-C20`) showed uniform-CRLF conversion from originally mixed line endings (for example `B24_lesson.md`: `16,140` bytes in `File_Catalog.csv` vs `16,142` uniform-CRLF / `16,053` LF bytes on disk, with identical line counts and headings). No source content was altered. `Source_Index.jsonl` preserves the original `pinned_drive_sha256` alongside the workspace LF-normalized `sha256`.

## 4. Future Expansion Blueprint: Bridge to Procurement Part D and E (`R9`–`R12`)

This vault taxonomy prepares `Procurement Knowledge Vault` directly for **Part D (`R9`–`R10`, 80h, G4)** and **Part E (`R11`–`R12`, 100h, G5)** per `Sources/00_Course_Hub/C_to_D_Handover.md`:

| Target Procurement Track | Management V3 Capabilities Reused | Current Vault Bridge Notes & Playbooks | Planned Future Vault Expansion (After Part D/E Authoring) |
| --- | --- | --- | --- |
| **`R9` · Supplier Performance, CAPA & Continuity (40h)** | `M08` (`WBR/MBR`, `Five Whys`, `PDCA`, SOP control matrix, continuity drills, `K08a/b/c`), `M07` cross-functional ownership | `K-PERFORMANCE` → `PM-OPS-CADENCE` (`E08`) → `K-OPERATING-HANDOVER`, `KM-PDCA-CADENCE`, `KM-SOP-CONTROLS`, `CM-OPS-GOVERNANCE` | Promote R9 supplier scorecard templates, 3-period post-C16 simulated supplier dataset (`NG-27`/`NS-27`), CAPA effectiveness check note, and renewal/rebid/exit decision playbooks. |
| **`R10` · Demand, Replenishment, Capacity & Quality (40h)** | `M05` (`L + R` protection period, `MOQ`, `FEFO`, `Quality Hold`, mock recall, `K05`–`K07`, `K10`–`K11`), `M03` (`13-week Cash Forecast`, `K03`) | `K-SUPPLY-PLAN` → `KM-REPLENISHMENT` → `DM-OPS-PLAN` (`E05`) → `KM-PERISHABLE-FEFO` → `CM-VN-DAIRY-01`, `PM-MOQ-DISCOUNT`, `PM-COLD-HOLD` | Add safety-stock/service-level policy selection note (conditional depth), statistical forecast error diagnostics (`WAPE`/`Bias` stockout censoring), and G4 disruption/demand-spike case. |
| **`R11` · Category Strategy & Value Improvement (Part E)** | `M04` (`Cost-to-Serve`, `Flexed Budget Variance Bridge`, `K04`, `K09`), `M06` (`SP01`–`SP06`, cannibalization, multi-batch Peak Funding) | `KM-UNIT-ECONOMICS`, `KM-BUDGET-BRIDGE`, `DM-BUDGET-REVIEW` (`E04`), `KM-ASSORTMENT`, `KM-BATCH-CASH`, `DM-PRODUCT-GATE` (`E06`) | Add category strategy lifecycle playbook, realized vs projected benefits register (`K-BENEFITS` ↔ `K09`), end-of-life/exit plan, and Vietnam GT/MT/HoReCa channel settlement notes. |
| **`R12` · Capstone & Defense Portfolio (`G4`/`G5`, Part E)** | `M10` (`90-day Plan`, incremental P&L/Cash business case, `R01`–`R11` Manager Portfolio, JD Match) | `KM-STRATEGY-EXEC`, `TM-MANAGER-PORTFOLIO` (`E10`), `CM-ROLE-BENCHMARK` | Link learner G4/G5 goods and services portfolio records (once assessed, currently `UNASSESSED`) and separate curriculum quality checks from demonstrated competence. |

## 5. Secondary Backlog (Out of Current Scope, Trigger-Based)

1. Convert the 18 blueprints in `Template_Fields_V3.csv` into formula-driven Excel / Power Query learner workbooks with separate solution states (mirroring Parts A–C).
2. Add conditional technical notes (Power BI semantic models, read-only SQL reconciliation matching `E02` control totals, WMS/OMS master-data walkthroughs) only when a target JD or workplace pain triggers them.
3. Expand Vietnam sector depth (GT/MT/HoReCa rebates, consignment settlement bridges, egg breakage tolerances, pasteurized vs UHT milk cold-chain specs) backed by statutory legal texts and specialist Food QA / Tax / VAS review.
