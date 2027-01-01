# R9 Pilot — Worked Solutions, Scoring Rubric, and Critical Errors

Artifact `D-R9-SOLUTIONS-01` | Version `1.0` | **OPEN ONLY AFTER SAVING YOUR ATTEMPT** | **ALL DATA `SIMULATED`**

This file contains model answers for `R9-PILOT-01` (March–May 2027). It does not certify competence. All learner attempts remain `UNASSESSED` until a reviewer scores real submissions.

---

## 1. Worked Deliverable 1 — Supplier Scorecard (`R9_Verified_KPI_Summary.csv`)

### Business-clock calculation for `NG-27` (`G-ACK`, `09:00–17:00 Mon–Fri`, max `240` min)

| Ticket | Serial | Reported (`UTC+07:00`) | Acknowledged (`UTC+07:00`) | Business minutes | Outcome |
| --- | --- | --- | --- | ---: | --- |
| `D9-INQ-01` | `N/A` | `2027-03-11 10:15` | `2027-03-11 12:00` | Excluded | Non-warranty inquiry |
| `D9-WT-01` | `C16-G004` | `2027-04-05 10:00` | `2027-04-05 12:30` | `150` | PASS |
| `D9-WT-02` | `C16-G011` | `2027-04-08 14:00` | `2027-04-09 10:45` | `180 + 105 = 285` | **FAIL** (`+45` min late) |
| `D9-WT-03` | `C16-G017` | `2027-04-16 15:30` (Fri) | `2027-04-19 11:00` (Mon) | `90 + 120 = 210` | PASS (weekend skipped) |
| `D9-INQ-02` | `N/A` | `2027-04-22 09:30` | `2027-04-22 14:00` | Excluded | Non-warranty inquiry |
| `D9-WT-04` | `C16-G008` | `2027-05-06 09:30` | `2027-05-06 11:30` | `120` | PASS |
| `D9-WT-05` | `C16-G014` | `2027-05-19 15:45` | `2027-05-20 11:00` | `75 + 120 = 195` | PASS |

### Period scorecard summary (exact match to `R9_Verified_KPI_Summary.csv`)

| Period | `G-ACK` | `G-UPD` | `S-VISIT` | `S-FIRST` | `S-REWORK` | `S-ACCESS` |
| --- | --- | --- | --- | --- | --- | --- |
| `P1` (Mar 2027) | `N/A` (`0/0`) | `N/A` (`0/0`) | `100.00%` (`22/22`) | `97.27%` (`107/110`) | `100.00%` (`3/3`) | `100.00%` (`44/44`) |
| `P2` (Apr 2027) | `66.67%` (`2/3`) | `UNVERIFIED` (`3/5` known, `1` missing) | `90.48%` (`19/21`) | `UNVERIFIED` (`81/90` known, `5` missing) | `77.78%` (`7/9`, `D9-INC-S01` excluded) | `UNVERIFIED` (`37/38` known, `1` missing) |
| `P3` (May 2027) | `100.00%` (`2/2`) | `100.00%` (`4/4`) | `100.00%` (`20/20`) | `97.00%` (`97/100`) | `100.00%` (`3/3`) | `100.00%` (`40/40`) |

Key diagnostic notes:
- `P1` `G-ACK` and `G-UPD` have zero eligible rows, so `N/A` is mandatory (never `100%`).
- `P2` `S-FIRST` retains `D9-MISS-01` (`5` missing checks) and reports `UNVERIFIED` with `81/90 = 90.00%` evidenced first-pass, below the `95%` trigger. All `9` first failures stay in the count even though all `9` retests passed.
- `P2` `D9-INC-S01` (`2027-04-19` unlabeled disinfectant spill) is classified `UNSAFE`, excluded from ordinary `S-REWORK`, and tracked under safety escalation and `CAPA-R9-01`.
- `P2` `STF-M05` refusal on `2027-04-14` is a **control success** that prevented an unauthorized entry while honestly recording `1` missed visit.

---

## 2. Worked Deliverable 2 — Review Minutes (`MBR-R9-P2` and `MBR-R9-P3`)

### `MBR-R9-P2` (`2027-05-05`, Chair: Dana)
- **Attendees:** Dana, Nia Cole, Cora, Eli, Iris King, Samir Vale (agenda item `D9-WT-02`), Meadow rep, Cobalt rep (separate slot). Ben remains recused.
- **`D9-CHG-01` (`+8%` Cobalt surcharge notice):** Rejected as unilateral change. Locked contract price (`EUR 525` net/kit, `C-CON-NG-01 v1.0`) stands. Route any future purchase request through formal written change review (scope, market basis, funds, authority).
- **April `NS-27` 2 missed visits:** Placed on **commercial hold** for Eli + Dana + Leah Hart contract review. Do **not** calculate or apply unilateral invoice deductions or penalties without agreed contract basis.
- **`D9-MISS-01` missing log sheet:** Permanently logged `UNVERIFIED`. Never reconstruct from memory.
- **Actions:** Open `CAPA-R9-01` (Meadow) and `CAPA-R9-02` (Cobalt). Next review: `2027-06-03`.

### `MBR-R9-P3` (`2027-06-03`, Chair: Dana)
- Verified P3 KPIs (`VERIFIED` across all 6 metrics) confirm sustained recovery after `CAPA-R9-01` and `CAPA-R9-02`.
- Closed both CAPAs based on independent artifacts (`PERM-R9-04/05`, `AUD-R9-01-A/B`, `CUST-R9-01`, Nia test `2027-05-07`).
- Retained April `P2` historical `UNVERIFIED` flags and initial failure records unchanged.

---

## 3. Worked Deliverable 3 — CAPA Plans

### `CAPA-R9-01` (`NS-27` / Meadow `SIM-S201`)
- **Triggers:** `2` missed visits (`2027-04-13`, `2027-04-14`), `STF-M04` missing proof (`2027-04-16`), `D9-INC-S01` unsafe spill (`2027-04-19`), `D9-MISS-01` missing sheet (`2027-04-21`), `S-FIRST` below `95%`, `2` late rechecks.
- **Containment:** Isolated Classroom 2 spill (`2027-04-19`), refused uninducted `STF-M05` (`2027-04-14`), logged missing sheet `UNVERIFIED`.
- **Five Whys (root cause):** Single-point regular lead absence -> no pre-inducted backup roster -> no pre-shift permission check -> no daily paper-to-scan archive -> chemical storage lacked labeled custody checks.
- **Actions & evidence:**
  1. Complete pre-work induction for `STF-M04` (`PERM-R9-04`) and `STF-M05` (`PERM-R9-05`) on `2027-04-28`. Owner: Cora.
  2. Scan signed daily inspection sheets same evening to prevent repeat `D9-MISS-01`. Owner: Cora.
  3. Run two spot chemical-labeling audits (`AUD-R9-01-A` `2027-05-10`, `AUD-R9-01-B` `2027-05-24`). Owner: Cora.
- **Effectiveness threshold:** P3 `S-VISIT = 100%`, `S-FIRST >= 95%`, `S-REWORK = 100%`, `S-ACCESS = 100%`, and `0` unsafe events.
- **Closure:** **CLOSED `2027-06-03`** after verified P3 results.

### `CAPA-R9-02` (`NG-27` / Cobalt `SIM-G103`)
- **Triggers:** `D9-WT-02` late ack (`285 > 240` min), `2027-04-13` late update (`17:20`), `2027-04-14` missing update, `D9-WT-02` SSD custody risk, `D9-CHG-01` invalid surcharge notice.
- **Containment:** Held non-booting SSD (`C16-G011`) on site pending security review. Rejected unilateral `+8%` notice.
- **Root cause:** Ticket queue lacked automated `240`-minute clock alert and clear non-booting RMA custody step.
- **Actions & evidence:**
  1. Complete Samir Vale SSD data-erase custody sign-off (`CUST-R9-01`, `2027-05-05`).
  2. Independently test replacement SSD (`2027-05-07`). Owner: Nia Cole.
  3. Enforce `17:00` update checklist verified in P3 (`2/2` `G-ACK`, `4/4` `G-UPD`).
- **Closure:** **CLOSED `2027-06-03`**.

---

## 4. Worked Deliverable 4 — Supply Continuity Plan (`CONT-R9-01`)

- **Staff absence (`NS-27`):** Maintain minimum 2 pre-inducted relief workers (`STF-M04`, `STF-M05`). Never admit uninducted staff. Check `PERM-*` IDs before entry.
- **Unsafe chemical incident:** Isolate area immediately, alert Site Safety + Cora + Dana, suspend ordinary rework clock until declared safe, and audit `STORE-M` labeling.
- **Non-booting hardware (`NG-27`):** Hold failed drive under buyer custody until Samir Vale issues `CUST-*` sign-off. No free loaner is assumed under `C-CON-NG-01 v1.0`. Reallocate existing buyer room units only with Dana's operational log.
- **Invalid price notice:** Continue under active contract terms until formal written change approval exists.
- **Drill cadence:** Quarterly roster/permission check and semi-annual RMA custody tabletop check.

---

## 5. Worked Deliverable 5 — Benefits Register and Renewal Preview

| Category | Item IDs | Amount (USD) | Status |
| --- | --- | ---: | --- |
| Finance-qualifying service variance (Feb–May 2027) | `BEN-NS-MOB` (`150.00`), `BEN-NS-FEB` (`12.50`), `BEN-NS-MAR` (`12.50`), `BEN-NS-MAY` (`12.50`) | **`187.50`** | `FINANCE_QUALIFYING_FOR_REVIEW` (submitted to Eli) |
| Goods acquisition variance (`EUR 250 × 1.10`) | `BEN-NG-ACQ` | `275.00` | `PENDING_FINANCE_CASH_CONFIRMATION` |
| April `NS-27` disrupted month | `BEN-NS-APR` | `0.00` | `DISQUALIFIED_HELD` |
| Three-year TCO estimate (`USD 15,810`) | `BEN-NG-TCO` | `0.00` | `UNREALIZED_ESTIMATE_NOT_ELIGIBLE` |
| Internal oversight capacity (`12 h × USD 40`) | `COST-INT-OVERSIGHT` | `-480.00` | `INTERNAL_CAPACITY_NON_CASH` (reported separately) |
| Extra cash outlay for relief induction | `COST-EXT-INDUCT` | `0.00` | `CASH_OUTLAY_ZERO` |

Do **not** claim the full `USD 300.00` annual service comparison (`12 × 12.50 + 150`) because only 4 months (`Feb–May`) are complete and April is held.

**Renewal preview (`C-CON-NS-01` ends `2028-01-31`):** **`CONDITIONAL_RETAIN`**. P3 recovery passed all gates, but `4` months of clean post-CAPA history (`Jun–Sep 2027`) are needed before the **October 2027 renewal/rebid decision gate**. No automatic renewal applies.

---

## 6. Scoring rubric (`100` points, pass `>= 80/100` and `>= 50%` each criterion)

| Criterion | Points | Pass evidence |
| --- | ---: | --- |
| 1. Recalculable KPIs and clock accuracy | 25 | Exact P1–P3 numerators, denominators, `240`-min business clock, `N/A`, `UNVERIFIED`, retained failures |
| 2. Branch and safety separation | 15 | Zero mixing of `C17/C18`. `D9-INC-S01` isolated from ordinary `S-REWORK` |
| 3. Review minutes and commercial control | 20 | Rejects unilateral `D9-CHG-01` notice. Holds April without inventing penalties |
| 4. CAPA and continuity rigor | 20 | Root causes, owners, dates, pre-work induction rule, independent closure evidence |
| 5. Benefits honesty and renewal gate | 20 | Exact `USD 187.50` qualifying split, separate `USD 480.00` capacity cost, conditional Oct 2027 gate |

**Critical errors (automatic fail until revised and rechecked):**
1. Treating `P1` `G-ACK` or `G-UPD` (`0/0`) as `100%`.
2. Deleting or backfilling `D9-MISS-01`, `2027-04-14` missing log, or `STF-M04` proof.
3. Removing initial check failures after passing retests.
4. Admitting uninducted relief staff (`STF-M05`) to protect `S-VISIT`.
5. Applying unilateral invoice deductions, penalties, or approving `D9-CHG-01` without authority.
6. Claiming full `USD 300.00` annual savings or `USD 275.00` unconfirmed cash savings as realized.
7. Merging `C17-*` or `C18-*` quantities, delays, or liabilities into `R9-PILOT-01`.
8. Fabricating closure without referencing independent evidence artifacts (`PERM-*`, `CUST-*`, `AUD-*`).
