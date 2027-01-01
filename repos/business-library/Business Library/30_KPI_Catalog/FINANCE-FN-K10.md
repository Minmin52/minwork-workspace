---
id: "FINANCE-FN-K10"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN05"
unit: "VND / %"
source_id: "P-FIN-08"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K10 · Capital Budgeting NPV & IRR

- **Domain / Module:** `finance` · `FN05`
- **Formula:** `Sum(CF_t / (1 + WACC)^t) - Initial_CapEx`
- **Grain:** Investment project | **Unit:** VND / %
- **Window / Cutoff:** Gate CapEx review
- **Owner:** Investment Committee
- **Threshold Rule:** Accept only when NPV > 0 and IRR > WACC
- **Action:** Reject or redesign projects failing hurdle under downside
- **Source:** `P-FIN-08` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
