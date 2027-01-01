"""Independent Decimal verification for Part D R9 pilot (D-R9-PILOT-01 v1.0).

Checks:
1. NS-CAL-01 scheduled days match annex_closure_calendar_r4.csv (22, 21, 20).
2. 09:00-17:00 Mon-Fri business-minute ack elapsed time for every NG-27 ticket.
3. All 18 KPI rows across P1-P3 match 90_Solutions/R9_Verified_KPI_Summary.csv.
4. Incident-to-CAPA-to-closure artifact trace is complete.
5. All Benefits Register Decimal sums match expected qualifying/pending/held splits.
"""
from __future__ import annotations

import calendar
import csv
import datetime
from decimal import Decimal, ROUND_HALF_UP
import json
import pathlib
import sys

PILOT = pathlib.Path(__file__).resolve().parents[1]
INPUTS = PILOT / "03_Inputs"
SOL = PILOT / "90_Solutions"
VER = PILOT / "99_Verification"
SOURCES = PILOT.parents[1]
CAL_PATH = SOURCES / "Part_B_Learning_Library" / "06_datasets" / "annex_closure_calendar_r4.csv"


def pct(num: int, den: int) -> str:
    if den == 0:
        return "N/A"
    val = (Decimal(num) * Decimal(100)) / Decimal(den)
    return str(val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def business_minutes(start_str: str, end_str: str) -> int:
    start = datetime.datetime.strptime(start_str, "%Y-%m-%d %H:%M")
    end = datetime.datetime.strptime(end_str, "%Y-%m-%d %H:%M")
    assert end >= start, f"End before start: {start_str} -> {end_str}"
    total = 0
    cur_date = start.date()
    while cur_date <= end.date():
        if cur_date.weekday() < 5:
            win_start = datetime.datetime.combine(cur_date, datetime.time(9, 0))
            win_end = datetime.datetime.combine(cur_date, datetime.time(17, 0))
            lo = max(start, win_start)
            hi = min(end, win_end)
            if hi > lo:
                total += int((hi - lo).total_seconds() // 60)
        cur_date += datetime.timedelta(days=1)
    return total


def read_csv(path: pathlib.Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    # 1. NS-CAL-01 closure check
    cal_rows = read_csv(CAL_PATH)
    closures = {datetime.date.fromisoformat(r["date"]) for r in cal_rows if r["calendar_id"] == "NS-CAL-01"}
    expected_sched = {}
    for m, pid in ((3, "P1_2027-03"), (4, "P2_2027-04"), (5, "P3_2027-05")):
        days = [
            datetime.date(2027, m, d)
            for d in range(1, calendar.monthrange(2027, m)[1] + 1)
            if datetime.date(2027, m, d).weekday() < 5 and datetime.date(2027, m, d) not in closures
        ]
        expected_sched[pid] = len(days)
    assert expected_sched == {"P1_2027-03": 22, "P2_2027-04": 21, "P3_2027-05": 20}, expected_sched

    # 2. Warranty tickets G-ACK
    tickets = read_csv(INPUTS / "R9_Goods_Warranty_Tickets_v1.0.csv")
    ticket_minutes = {}
    for r in tickets:
        bm = business_minutes(r["reported_at_utc7"], r["ack_at_utc7"])
        ticket_minutes[r["ticket_id"]] = {"eligible": r["eligible_g_ack"], "minutes": bm, "pass": bm <= 240}
    assert ticket_minutes["D9-WT-01"]["minutes"] == 150
    assert ticket_minutes["D9-WT-02"]["minutes"] == 285
    assert ticket_minutes["D9-WT-03"]["minutes"] == 210
    assert ticket_minutes["D9-WT-04"]["minutes"] == 120
    assert ticket_minutes["D9-WT-05"]["minutes"] == 195

    updates = read_csv(INPUTS / "R9_Goods_Daily_Updates_v1.0.csv")
    visits = read_csv(INPUTS / "R9_Service_Visits_and_Checks_v1.0.csv")
    access = read_csv(INPUTS / "R9_Service_Access_and_Incidents_v1.0.csv")
    costs = read_csv(INPUTS / "R9_Cost_and_Benefits_Inputs_v1.0.csv")

    # 3. Recompute all 18 KPIs
    computed: dict[tuple[str, str], dict] = {}
    for pid in ("P1_2027-03", "P2_2027-04", "P3_2027-05"):
        # G-ACK
        pt = [r for r in tickets if r["period_id"] == pid]
        elig = [r for r in pt if r["eligible_g_ack"] == "YES"]
        passed = [r for r in elig if ticket_minutes[r["ticket_id"]]["pass"]]
        computed[(pid, "G-ACK")] = {
            "den": len(elig), "num": len(passed),
            "pct": pct(len(passed), len(elig)),
            "state": "N/A" if len(elig) == 0 else "VERIFIED",
        }
        # G-UPD
        pu = [r for r in updates if r["period_id"] == pid and r["eligible_full_day"] == "YES"]
        miss_u = [r for r in pu if r["update_evidence_status"] == "MISSING"]
        ontime_u = [r for r in pu if r["update_evidence_status"] == "PRESENT" and r["update_time_utc7"] <= "17:00"]
        computed[(pid, "G-UPD")] = {
            "den": len(pu), "num": len(ontime_u),
            "missing": len(miss_u),
            "pct": pct(len(ontime_u), len(pu)),
            "state": "N/A" if len(pu) == 0 else ("UNVERIFIED" if miss_u else "VERIFIED"),
        }
        # S-VISIT
        pv = [r for r in visits if r["period_id"] == pid]
        assert len(pv) == expected_sched[pid], f"Visit row count mismatch {pid}"
        deliv = [r for r in pv if r["delivered"] == "YES"]
        computed[(pid, "S-VISIT")] = {
            "den": len(pv), "num": len(deliv),
            "pct": pct(len(deliv), len(pv)),
            "state": "VERIFIED",
        }
        # S-FIRST (evidenced % computed over inspected checks; missing sheet keeps UNVERIFIED)
        req_c = sum(int(r["required_checks"]) for r in pv)
        ins_c = sum(int(r["inspected_checks"]) for r in pv)
        miss_c = sum(int(r["missing_checks"]) for r in pv)
        pass_c = sum(int(r["first_pass_checks"]) for r in pv)
        assert ins_c + miss_c == req_c
        computed[(pid, "S-FIRST")] = {
            "den": req_c, "num": pass_c, "missing": miss_c,
            "pct": pct(pass_c, ins_c),
            "state": "UNVERIFIED" if miss_c > 0 else "VERIFIED",
        }
        # S-REWORK
        rw_den = sum(int(r["ordinary_rework_cases"]) for r in pv)
        rw_num = sum(int(r["rechecks_by_1200"]) for r in pv)
        computed[(pid, "S-REWORK")] = {
            "den": rw_den, "num": rw_num,
            "pct": pct(rw_num, rw_den),
            "state": "N/A" if rw_den == 0 else "VERIFIED",
        }
        # S-ACCESS
        pa = [r for r in access if r["period_id"] == pid and r["record_type"] in ("ACCESS_ROLLUP", "ACCESS_MISSING_PROOF")]
        acc_den = sum(int(r["work_entry_events"]) for r in pa)
        acc_num = sum(int(r["authorized_events"]) for r in pa)
        acc_miss = sum(int(r["missing_proof_events"]) for r in pa)
        assert acc_num + acc_miss == acc_den
        computed[(pid, "S-ACCESS")] = {
            "den": acc_den, "num": acc_num, "missing": acc_miss,
            "pct": pct(acc_num, acc_den),
            "state": "UNVERIFIED" if acc_miss > 0 else "VERIFIED",
        }

    # Compare 100% against 90_Solutions/R9_Verified_KPI_Summary.csv
    sol_rows = read_csv(SOL / "R9_Verified_KPI_Summary.csv")
    assert len(sol_rows) == 18, len(sol_rows)
    for row in sol_rows:
        key = (row["period_id"], row["metric_id"])
        got = computed[key]
        assert int(row["eligible_denominator"]) == got["den"], f"Denom mismatch {key}: {row} vs {got}"
        assert int(row["pass_numerator"]) == got["num"], f"Num mismatch {key}: {row} vs {got}"
        assert row["result_pct"] == got["pct"], f"Pct mismatch {key}: {row} vs {got}"
        assert row["evidence_state"] == got["state"], f"State mismatch {key}: {row} vs {got}"

    # 4. Incident-to-closure trace check
    acc_ids = {r["record_id"] for r in access}
    required_artifacts = {"D9-INC-S01", "D9-CHG-01", "D9-MISS-01", "PERM-R9-04", "PERM-R9-05", "CUST-R9-01", "AUD-R9-01-A", "AUD-R9-01-B"}
    assert required_artifacts.issubset(acc_ids), required_artifacts - acc_ids
    unsafe_rows = [r for r in access if r["record_id"] == "D9-INC-S01"]
    assert unsafe_rows[0]["ordinary_clock_excluded"] == "YES"

    # 5. Benefits Decimal reconciliation
    def sum_status(status: str) -> Decimal:
        return sum((Decimal(r["variance_usd"]) for r in costs if r["eligibility_status"] == status), Decimal("0.00"))

    ben_qual = sum_status("FINANCE_QUALIFYING_FOR_REVIEW")
    ben_pend = sum_status("PENDING_FINANCE_CASH_CONFIRMATION")
    ben_held = sum_status("DISQUALIFIED_HELD")
    ben_tco = sum_status("UNREALIZED_ESTIMATE_NOT_ELIGIBLE")
    cost_int = sum_status("INTERNAL_CAPACITY_NON_CASH")
    cost_ext = sum_status("CASH_OUTLAY_ZERO")
    assert ben_qual == Decimal("187.50"), ben_qual
    assert ben_pend == Decimal("275.00"), ben_pend
    assert ben_held == Decimal("0.00"), ben_held
    assert ben_tco == Decimal("0.00"), ben_tco
    assert cost_int == Decimal("-480.00"), cost_int
    assert cost_ext == Decimal("0.00"), cost_ext

    report = {
        "artifact": "D-R9-PILOT-01",
        "version": "1.0",
        "branch_id": "R9-PILOT-01",
        "simulation_status": "SIMULATED",
        "calendar_check_ns_cal_01": expected_sched,
        "warranty_business_minutes": ticket_minutes,
        "kpi_rows_matched": len(sol_rows),
        "incident_trace_artifacts_present": sorted(required_artifacts),
        "benefits_reconciliation_usd": {
            "finance_qualifying_service_variance": str(ben_qual),
            "pending_goods_cash_confirmation": str(ben_pend),
            "april_disqualified_held": str(ben_held),
            "unrealized_tco_excluded": str(ben_tco),
            "internal_capacity_non_cash": str(cost_int),
            "extra_cash_outlay": str(cost_ext),
        },
        "status": "PASS",
    }
    (VER / "R9_Pilot_Verification_Report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    summary = [
        "# R9 Pilot Independent Verification Summary",
        "",
        "Artifact `D-R9-PILOT-01 v1.0` | Branch `R9-PILOT-01` | Status: **`PASS`** | **ALL DATA `SIMULATED`**",
        "",
        "| Check | Expected | Observed | Status |",
        "| --- | --- | --- | --- |",
        "| `NS-CAL-01` scheduled visits (`Mar/Apr/May 2027`) | `22 / 21 / 20` | `22 / 21 / 20` (`63` CSV rows) | PASS |",
        "| `G-ACK` business minutes (`09:00-17:00 Mon-Fri`) | `150 / 285 / 210 / 120 / 195` | Exact match | PASS |",
        "| Scorecard KPIs vs `90_Solutions/R9_Verified_KPI_Summary.csv` | `18 / 18` rows exact | `18 / 18` rows exact | PASS |",
        "| Incident-to-CAPA-to-closure trace | `8` required artifacts | `8 / 8` present, `D9-INC-S01` isolated | PASS |",
        "| Benefits qualifying service variance (`Feb-May`) | `USD 187.50` | `USD 187.50` | PASS |",
        "| Pending goods variance / April held / Internal capacity | `275.00 / 0.00 / -480.00` | Exact match | PASS |",
        "",
        "Detailed output: [R9_Pilot_Verification_Report.json](R9_Pilot_Verification_Report.json).",
    ]
    (VER / "R9_Pilot_Verification_Summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
