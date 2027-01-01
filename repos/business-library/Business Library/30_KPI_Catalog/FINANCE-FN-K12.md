---
id: "FINANCE-FN-K12"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN06"
unit: "Percentage"
source_id: "P-FIN-10"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K12 · E-Invoice Exception Rate %

- **Domain / Module:** `finance` · `FN06`
- **Formula:** `Adjusted_or_Replaced_Invoices / Total_Issued_Invoices`
- **Grain:** Company / month | **Unit:** Percentage
- **Window / Cutoff:** Monthly VAT declaration
- **Owner:** AR & Tax Lead
- **Threshold Rule:** Keep <=1.0% error rate; zero cancelled-error shortcuts
- **Action:** Fix order-entry master data and buyer tax IDs
- **Source:** `P-FIN-10` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
