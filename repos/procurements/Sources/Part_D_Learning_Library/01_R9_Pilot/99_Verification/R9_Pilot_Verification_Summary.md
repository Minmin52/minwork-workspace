# R9 Pilot Independent Verification Summary

Artifact `D-R9-PILOT-01 v1.0` | Branch `R9-PILOT-01` | Status: **`PASS`** | **ALL DATA `SIMULATED`**

| Check | Expected | Observed | Status |
| --- | --- | --- | --- |
| `NS-CAL-01` scheduled visits (`Mar/Apr/May 2027`) | `22 / 21 / 20` | `22 / 21 / 20` (`63` CSV rows) | PASS |
| `G-ACK` business minutes (`09:00-17:00 Mon-Fri`) | `150 / 285 / 210 / 120 / 195` | Exact match | PASS |
| Scorecard KPIs vs `90_Solutions/R9_Verified_KPI_Summary.csv` | `18 / 18` rows exact | `18 / 18` rows exact | PASS |
| Incident-to-CAPA-to-closure trace | `8` required artifacts | `8 / 8` present, `D9-INC-S01` isolated | PASS |
| Benefits qualifying service variance (`Feb-May`) | `USD 187.50` | `USD 187.50` | PASS |
| Pending goods variance / April held / Internal capacity | `275.00 / 0.00 / -480.00` | Exact match | PASS |

Detailed output: [R9_Pilot_Verification_Report.json](R9_Pilot_Verification_Report.json).
