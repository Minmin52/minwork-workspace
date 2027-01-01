# Management and Procurement Integration Demo

This folder holds a standalone demo of theoretical integration between Procurement and Operations Management. It keeps all original project folders read-only.

## Folder layout

| Layer | Folder | Purpose |
| --- | --- | --- |
| Layer 1 | `01_Raw_Research/` | Holds the Procurement vault extract, downloaded external literature, and source manifest. |
| Layer 2 | `02_Markitdown_Staging/` | Holds unmodified Markdown files that `markitdown` built from PDF, XLSX, CSV, and HTML sources. |
| Layer 3 | `Integrated_P2P_O2C_Vault/` | Holds the curated Obsidian vault in English under ASD-STE100 rules. |

## Scope of the theory demo

This demo links Procure-to-Pay (`P2P`) commitments from Procurement Parts A to C with Order-to-Cash (`O2C`) and working capital controls from Management V3 Modules `M01` to `M06`.

- Procurement concepts cover total cost of ownership (`TCO`), minimum order quantity (`MOQ`), lead time, payment terms, receipt, acceptance, and invoice holds.
- Management concepts cover the cash conversion cycle (`CCC`), periodic replenishment over the protection period, perishable shelf life (`FEFO`), batch peak funding, and flexible budgets.
- A simulated Vietnam chilled dairy case (`CASE-VN-DAIRY-01`) links every formula to auditable numbers in `VND`.

## Open the demo vault

1. Open Obsidian Desktop.
2. Select **Manage Vaults** and choose **Open folder as vault**.
3. Open `Integrated_P2P_O2C_Vault` inside this folder.
4. Start at `START_HERE.md`.

## Run the pipeline again

Run `02_Markitdown_Staging/run_markitdown_pipeline.ps1` to rebuild all 11 staged Markdown files from their pinned inputs. Read `Integrated_P2P_O2C_Vault/LLM_ACCESS.md` for read-only AI lookup and Graphify commands.
