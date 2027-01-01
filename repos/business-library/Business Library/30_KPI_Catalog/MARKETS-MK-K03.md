---
id: "MARKETS-MK-K03"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK03"
unit: "Gates passed (0 to 5)"
source_id: "P-MKT-05"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K03 · ADAMS Segment Qualification Score

- **Domain / Module:** `markets` · `MK03`
- **Formula:** `Count_Passed_ADAMS_Gates (5 binary evidence checks)`
- **Grain:** Candidate customer segment | **Unit:** Gates passed (0 to 5)
- **Window / Cutoff:** Pre-GTM Gate G1
- **Owner:** Commercial Lead
- **Threshold Rule:** All 5 gates must equal PASS with cited evidence (5/5 required)
- **Action:** Reject or redefine segment if any single ADAMS criterion lacks evidence
- **Source:** `P-MKT-05` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
