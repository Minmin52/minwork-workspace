---
id: "QA-VERIFICATION"
type: "maintenance"
domain: "Verification"
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Verification and ASD-STE100 Audit Report

This report records automated test results for `Integration_Demo_P2P_O2C` revision **2026-12-11.demo-v1** on the local mounted drive (`D:\Workspace\repos\procurements`).

## Environment and access scope

- **Workspace**: Mounted Google Drive folder `D:\Workspace\repos\procurements\Integration_Demo_P2P_O2C`.
- **Runtime**: Python `3.14.10`, `markitdown 0.1.10`, Obsidian CLI (`D:\09. TOOLS\Obsidian\Obsidian.com`), and Graphify library (`D:\saigo\Projectless Data\tools\graphify\Lib\site-packages`).
- **Obsidian CLI access check**: `obsidian vaults verbose` listed two open vaults (`GE Full Audit Preview` and `English Knowledge Vault`). Because `Procurement Knowledge Vault` was not registered in the active desktop app, retrieval used its official read-only `00_Indexes/lookup.py` and pinned local files (revision `2026-11-24.163e51433773`) per project rules.
- **External research boundary**: `www.cips.org` returned `HTTP 403 Forbidden`, and `1prd-dxp.cips.org` returned an error page. No access control bypass occurred. OpenStax (`S-EXT-OPENSTAX-COST`, `301,442 bytes`, Rice University) supplied the open primary text on relevant and avoidable costs.

## Automated gate results

| QA gate | Scope checked | Measured outcome | Status |
| --- | --- | --- | --- |
| 1. `markitdown` CLI staging | 5 Management V3 files + 6 external HTML/PDF files | `11 / 11` conversions exited `0`, matched SHA-256 hashes, and excluded error templates | **PASS** |
| 2. `ASD-STE100` linter (`ste-lint.py`) | `README.md` + all `28` authored vault notes (`29` files, `6,968` words) | `0` hard violations (`--baseline 0`, exit `0`) | **PASS** |
| 3. JSON Canvas schema | `50_Maps/P2P to O2C Theoretical Integration.canvas` | `13` unique hex-16 nodes, `11` valid edges, `0` broken file paths | **PASS** |
| 4. Obsidian Bases YAML | `Integration_Matrix.base` and `Sources_and_Evidence.base` | `2 / 2` valid YAML files with `note.` property prefixes and `ASC` sort keys | **PASS** |
| 5. Internal wikilinks | Every `[[...]]` link across all vault notes | `119 / 119` resolved, `0` broken links | **PASS** |
| 6. AI `lookup.py` and Graphify | `search`, `open` note, `open` source lines, `relate` directed paths | `6 / 6` queries passed on `22` nodes, `56` edges, and `3` communities | **PASS** |
| 7. Micro-case arithmetic | `30_Cases/CASE_VN_DAIRY_01_Dataset.csv` and all 5 stages | Independent Python recalculation matched every `VND` figure and variance bridge | **PASS** |
| 8. Zero-modification boundary | Original Management V3 hashes and `handoff.md` timestamp | `0` bytes changed outside `Integration_Demo_P2P_O2C` | **PASS** |

## Notable check outputs

- **TCO and MOQ reversal (`CASE-VN-DAIRY-01`)**: Supplier Beta (`23,500 VND`, `MOQ 1,200`) incurs `4,700,000 VND` in Recognised Scrap (`K05`), raising usable unit cost to `28,200 VND` vs `25,000 VND` for Supplier Alpha.
- **Peak funding gap (`K03`)**: Supplier Beta (`Net 15`) hits a `-36,400,000 VND` trough (`66,400,000 VND` peak funding) before customer cash arrives on `Day 30`. Supplier Alpha (`Net 30`) stays positive at `+20,600,000 VND` (`9,400,000 VND` peak funding).
- **Flexible budget bridge (`K09`)**: Static profit (`14,900,000`) plus Sales Volume Variance (`+2,100,000`) minus Purchase Price Variance (`-1,800,000`) minus Fixed Variance (`-200,000`) equals Actual Profit (`15,000,000 VND`).
- **Cold-chain invoice hold (`C17`, `K08a-c`)**: Rejecting `40` warm cartons (`11°C`) holds `1,000,000 VND` (`22,500,000` billed vs `21,500,000` accepted) pending a signed Credit Note.

## Open manual checks

- Open `Integrated_P2P_O2C_Vault` inside Obsidian Desktop to inspect visual Canvas rendering and Bases table/kanban views.
- Open `70_Graphify/graphify-out/graph.html` in a web browser to explore the clustered interactive graph.
- Keep `handoff.md` unchanged until formal user acceptance of this demo.
