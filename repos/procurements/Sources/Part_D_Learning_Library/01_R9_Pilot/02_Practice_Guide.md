# R9 Pilot Practice Guide

Artifact `D-R9-PRACTICE-01` | Version `1.0` | Suggested time: `180–240` minutes | **Save your attempt before opening `90_Solutions/`**

## Required sequence

1. **Read the brief and verify branch isolation.** Confirm `C16-BASE` and `R9-PILOT-01` stay separate from `C17-*` and `C18-*` using `03_Inputs/R9_Branch_Continuity_Register_v1.0.csv`.
2. **Build Deliverable 1 — Supplier Scorecard (`04_Templates/T_R9_01_*`).**
   - Compute `G-ACK` and `G-UPD` for `NG-27` across P1–P3 using the `09:00–17:00 Mon–Fri` business clock (`240` minutes max for `G-ACK`, `17:00` boundary for `G-UPD`).
   - Compute `S-VISIT`, `S-FIRST`, `S-REWORK`, and `S-ACCESS` for `NS-27` across P1–P3 from all 63 scheduled-day rows.
   - Mark zero-denominator metrics `N/A` (never `100%`).
   - Mark metrics with missing required evidence `UNVERIFIED` alongside known counts. Do not drop missing rows.
   - Exclude `D9-INC-S01` (`UNSAFE`) from the ordinary `S-REWORK` clock and log it separately.
   - Retain all initial check failures even when retests pass.
3. **Build Deliverable 2 — Review Minutes (`04_Templates/T_R9_02_*`).**
   - Write `MBR-R9-P2` (dated `2027-05-05`) and `MBR-R9-P3` (dated `2027-06-03`).
   - Record how Dana routes `D9-CHG-01` (`+8%` surcharge notice) without granting unilateral price changes.
   - Record the April 2-missed-visit commercial hold without inventing unilateral invoice deductions or penalties.
4. **Build Deliverable 3 — CAPA Plan (`04_Templates/T_R9_03_*`).**
   - Create one CAPA for Meadow (`NS-27`: uninducted relief staffing, missed visits, chemical custody, missing sheet `D9-MISS-01`).
   - Create one CAPA for Cobalt (`NG-27`: late ack, daily update gap, non-booting SSD custody before RMA).
   - Use Five Whys, assign named owners, due dates, measurable effectiveness criteria, and independent verification evidence.
5. **Build Deliverable 4 — Supply Continuity Plan (`04_Templates/T_R9_04_*`).**
   - Cover staff absence, unsafe chemical incident, and non-booting hardware (no free loaner assumed).
   - Enforce pre-work individual induction rules. Never allow an uninducted substitute inside the annex.
   - State escalation triggers and drill cadence.
6. **Build Deliverable 5 — Benefits and Renewal Review (`04_Templates/T_R9_05_*`).**
   - Reconcile `NG-27` and `NS-27` baseline versus actual costs from `03_Inputs/R9_Cost_and_Benefits_Inputs_v1.0.csv`.
   - Separate Finance-qualifying service variances, pending cash-settlement items, disqualified/held periods, and non-cash internal capacity costs.
   - Recommend a preliminary renewal, rebid, or exit gate ahead of `2028-01-31`.

## Oral defense prompts (15 minutes)

1. Why is P1 `G-ACK` reported as `N/A` instead of `100%`?
2. Why did the gate team refuse `STF-M05` on `2027-04-14` even though it reduced `S-VISIT`?
3. Why does `D9-MISS-01` stay `UNVERIFIED` permanently instead of being rebuilt from memory?
4. Why can `NS-27` claim `USD 187.50` for Feb–May review with Eli instead of the full `USD 300.00` annual comparison?

## Self-check before opening `90_Solutions/`

- Every KPI row traces directly to raw CSV IDs and counts.
- No row from `C17-*` or `C18-*` enters P1–P3 totals.
- No unilateral deduction, penalty, or price increase is approved without contract basis and authority.
- No missing record is deleted or backfilled.
- Save your completed files with date and version before opening `90_Solutions/Worked_Solutions_R9_Pilot.md`.
