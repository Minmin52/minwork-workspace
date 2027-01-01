---
id: "FINANCE-FN-K08"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN05"
unit: "VND"
source_id: "P-FIN-08"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K08 · Free Cash Flow to Firm (FCFF)

- **Domain / Module:** `finance` · `FN05`
- **Formula:** `EBIT*(1 - Tax_Rate) + DA - CapEx - Delta_NWC`
- **Grain:** Company / year | **Unit:** VND
- **Window / Cutoff:** Annual valuation close
- **Owner:** Finance Director
- **Threshold Rule:** Positive FCFF required to self-fund growth
- **Action:** Re-sequence CapEx if working capital absorbs cash
- **Source:** `P-FIN-08` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
