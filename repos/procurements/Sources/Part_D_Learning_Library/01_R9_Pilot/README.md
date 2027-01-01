# Part D — R9 Supplier Performance, CAPA, and Continuity Pilot

Artifact `D-R9-PILOT-01` | Version `1.0` | **All commercial records, events, and outcomes are `SIMULATED`** (`branch_id = R9-PILOT-01`)

This pilot tests post-purchase supplier performance governance across three reporting periods (**P1 = March 2027**, **P2 = April 2027**, **P3 = May 2027**, `UTC+07:00`). It continues the standardized `C16-BASE` baseline without altering Parts A–C originals.

## Prerequisites and authoritative references

1. **Implemented baseline:** [C-R7-MODEL-IMPL-01 v1.0](../../01_Shared/Case_Master/90_Model_States/R7_Standardized_Implementation_v1.0.md) (`C-CON-NG-01 v1.0` / `PO-C-NG-01 v2`, `C-CON-NS-01 v1.0` / `PO-C-NS-01 v1.0`).
2. **Transaction continuation:** [C16-INPUT-01 v1.0](../../Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/03_Inputs/C16_Transaction_Source_Pack_v1.0.md) (`C16-BASE` only).
3. **Measurement dictionary:** [C-R7-METRIC-01 v1.0](../../Part_C_Learning_Library/02_R7/C13_Performance_Measurement_Setup/03_Inputs/01_Measurement_Design_Brief.md).
4. **Handover boundary:** [C-D-HANDOVER-MODEL-01 v1.0](../../00_Course_Hub/C_to_D_Handover.md).
5. **Annex closure calendar:** [annex_closure_calendar_r4.csv](../../Part_B_Learning_Library/06_datasets/annex_closure_calendar_r4.csv) (`NS-CAL-01`).
6. **Management governance bridge:** `Procurement Knowledge Vault/20_Playbooks_and_Tools/Run WBR and MBR cadences with an auditable SOP and risk log.md` (`PM-OPS-CADENCE`, `E08`).

## Folder layout and learner separation

| Path | Role | Open timing |
| --- | --- | --- |
| `01_Pilot_Brief.md` | Scenario, periods, roles, events, and branch rules | Open first |
| `02_Practice_Guide.md` | Sequenced tasks for the 5 deliverables | Open after brief |
| `03_Inputs/` | 6 immutable raw `SIMULATED` CSV datasets | Open during work |
| `04_Templates/` | 6 blank learner templates (no worked answers) | Copy to your work folder |
| `90_Solutions/` | Worked answers, verified KPI table, rubric, critical errors | Open **only after** saving your attempt |
| `99_Verification/` | Independent Python `Decimal` verification script and report | Reviewer / QA check |

Folder separation supports study order and is not a security boundary. Do not open `90_Solutions/` before you save a timestamped attempt.

## Five required learner deliverables

1. **Supplier Scorecard (`T_R9_01`):** Recalculate P1–P3 KPIs for `NG-27` and `NS-27`, preserving `N/A`, `UNVERIFIED`, and initial failures.
2. **Review Minutes (`T_R9_02`):** Draft P2 and P3 MBR minutes covering exceptions, `D9-CHG-01` price notice, and commercial holds.
3. **CAPA Plan (`T_R9_03`):** Produce root-cause analysis, containment, corrective actions, owners, dates, and effectiveness checks.
4. **Supply Continuity Plan (`T_R9_04`):** Cover staff absence, unsafe chemical spill, and hardware non-booting spares boundaries.
5. **Benefits and Renewal Review (`T_R9_05`):** Reconcile baseline versus actual costs, separate internal capacity cost, and frame the Oct 2027 renewal gate.

## Evidence and competence status

- All records carry `simulation_status = SIMULATED`. No real supplier contact, order, payment, or contract change is authorized.
- Learner progress and G4 competence remain **`UNASSESSED`** until a real attempt is reviewed against the rubric.
