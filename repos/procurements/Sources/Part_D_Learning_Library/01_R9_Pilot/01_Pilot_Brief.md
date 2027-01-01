# R9 Pilot Brief — Post-C16 Operational Performance (March–May 2027)

Artifact `D-R9-BRIEF-01` | Version `1.0` | Branch `R9-PILOT-01` | **ALL DATA `SIMULATED`**

## 1. Context and active continuation baseline

This pilot continues `C16-BASE` immediately after February 2027 (`C16-OPS-EXTRACT-01 v1.0`). Do **not** merge any Part C exception branch (`C17-*` or `C18-*`) into `R9-PILOT-01`. See `03_Inputs/R9_Branch_Continuity_Register_v1.0.csv` for exact isolation rules.

| Case | Contract & PO | Supplier | Active scope and terms |
| --- | --- | --- | --- |
| `NG-27` | `C-CON-NG-01 v1.0` / `PO-C-NG-01 v2` (Dock B location-only amendment) | Cobalt Technical Systems Ltd (`SIM-G103`) | 20 complete kits accepted Jan 8, 2027 (`C16-G001`–`C16-G020`). 3-year parts, labor, and both-way transport warranty. `EUR 525` net/kit (`EUR 10,500` net). `4` business-hour ack (`09:00–17:00 Mon–Fri`). Daily updates by `17:00` while unresolved. `30`-day invoice clock. No free loaner. |
| `NS-27` | `C-CON-NS-01 v1.0` / `PO-C-NS-01 v1.0` | Meadow Facility Services Ltd (`SIM-S201`) | `600 sqm`, `250` scheduled ordinary visits (`Feb 1, 2027–Jan 31, 2028`), `NS-CAL-01` calendar. `USD 1,137.50/month` + `USD 150` one-off mobilization (charged once in Feb 2027). Annual net `USD 13,800`. Next-open-day inspection `08:00`, rework request `09:00`, recheck `12:00`. `95%` `S-FIRST` diagnostic trigger. |

## 2. Reporting periods and `NS-CAL-01` calendar (`UTC+07:00`)

| Period | Calendar month | Approved closure (`NS-CAL-01`) | Scheduled ordinary visits | Supplier report / Reconcile / Review (1st–3rd Mon–Fri weekday) |
| --- | --- | --- | ---: | --- |
| `P1` | March 2027 (`2027-03`) | `2027-03-15` | `22` | `2027-04-01` / `2027-04-02` / `2027-04-05` |
| `P2` | April 2027 (`2027-04`) | `2027-04-15` | `21` | `2027-05-03` / `2027-05-04` / `2027-05-05` |
| `P3` | May 2027 (`2027-05`) | `2027-05-17` | `20` | `2027-06-01` / `2027-06-02` / `2027-06-03` |

Note: the C13 reporting calendar uses Monday–Friday weekdays for management review only. It does not alter `NS-CAL-01` service days or invoice clocks.

## 3. Roles and authority boundaries

- **Nia Cole** — Independent goods technical owner (`NG-27` warranty, serial tests, and RMA receipt).
- **Cora** — Service outcome owner (`NS-27` daily logs, `NS-A01` inspections, rechecks, and access proof).
- **Dana** — Contract coordinator (commercial logs, change routing, and MBR chair).
- **Eli** — Finance owner (funding, cash settlement confirmation, eligible payment approval, and benefits validation).
- **Iris King** — Process, ethics, and independence reviewer.
- **Samir Vale** — Security reviewer (non-booting device data-erase custody before RMA).
- **Leah Hart** — Classroom legal reviewer (no real-jurisdiction legal conclusion is issued here).
- **Jordan** — Escalation sponsor (decisions above delegated band or unresolved commercial disputes).
- **Ben** — Remains recused from `NG-27`. **Priya** — Prior evaluation role only.

## 4. Key operational events in P1–P3

1. **P1 (March 2027) — Steady start:** Zero eligible `NG-27` warranty tickets (`1` non-warranty inquiry `D9-INQ-01`). `NS-27` delivers all `22` visits with `107/110` first-pass checks and `44/44` authorized entries.
2. **P2 (April 2027) — Multi-issue stress period:**
   - **Cobalt (`NG-27`):** `3` eligible tickets (`D9-WT-01`, `D9-WT-02` non-booting SSD requiring data-custody review before RMA, `D9-WT-03`). One late ack, one late daily update, and one missing daily update record. On `2027-04-20`, Cobalt sends **`D9-CHG-01`** requesting an `+8%` surcharge on locked contract rates.
   - **Meadow (`NS-27`):** Regular lead `STF-M02` takes unplanned medical leave. `2027-04-13` is a no-show. On `2027-04-14`, uninducted relief worker `STF-M05` is properly refused at the gate (zero unauthorized entry). On `2027-04-16`, `STF-M04` works without a signed induction sheet on file. On `2027-04-19`, **`D9-INC-S01`** occurs: an unlabeled concentrated disinfectant spill near Classroom 2 (`UNSAFE`, immediate isolation). On `2027-04-21`, **`D9-MISS-01`** occurs: the 5-check paper log sheet goes missing (never backfill). Nine first-pass checks fail across P2 (`2` rework rechecks miss `12:00`).
3. **P3 (May 2027) — Controlled recovery and verification:**
   - Pre-work inductions `PERM-R9-04` (`STF-M04`) and `PERM-R9-05` (`STF-M05`) complete on `2027-04-28`.
   - Samir Vale signs SSD data-erase custody **`CUST-R9-01`** on `2027-05-05`. Nia tests the replacement SSD on `2027-05-07`.
   - Chemical custody audits **`AUD-R9-01`** pass on `2027-05-10` and `2027-05-24`.
   - `NS-27` delivers `20/20` visits (including 2 planned relief shifts on `2027-05-12` and `2027-05-13`), `97/100` first-pass checks, `3/3` on-time rechecks, and `40/40` authorized entries. `NG-27` hits `2/2` on-time ack and `4/4` on-time daily updates.

## 5. Immutable raw inputs (`03_Inputs/`)

- `R9_Branch_Continuity_Register_v1.0.csv`
- `R9_Goods_Warranty_Tickets_v1.0.csv`
- `R9_Goods_Daily_Updates_v1.0.csv`
- `R9_Service_Visits_and_Checks_v1.0.csv`
- `R9_Service_Access_and_Incidents_v1.0.csv`
- `R9_Cost_and_Benefits_Inputs_v1.0.csv`
