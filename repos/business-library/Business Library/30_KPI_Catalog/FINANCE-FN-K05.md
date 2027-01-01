---
id: "FINANCE-FN-K05"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN04"
unit: "Days"
source_id: "P-FIN-06"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K05 · Cash Conversion Cycle (CCC Days)

- **Domain / Module:** `finance` · `FN04`
- **Formula:** `DSO_Weighted + DIO - DPO`
- **Grain:** Company / quarter | **Unit:** Days
- **Window / Cutoff:** Quarterly rolling cutoff
- **Owner:** Treasury Lead
- **Threshold Rule:** Flag any CCC increase >7 days quarter-over-quarter
- **Action:** Tighten AR collections or negotiate supplier terms
- **Source:** `P-FIN-06` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
