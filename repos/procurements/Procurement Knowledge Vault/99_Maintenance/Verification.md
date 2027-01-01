# Verification

**Delivered revision 2026-12-22.85e7695ba015**

The local workspace vault is `D:\Workspace\repos\procurements\Procurement Knowledge Vault` (canonical Drive equivalent: `D:\Workspace\repos\procurements\Procurement Knowledge Vault`). Work Questions on [[START_HERE]] open curated Procurement A–C and Management M01–M10 methods, playbooks, cases, and verified source records.

| Area | Observed result |
| --- | --- |
| Protected originals | `git diff --stat Sources/ Management/ Integration_Demo_P2P_O2C/` is clean. Line-ending differences against older Drive SHA-256 hashes (`core.autocrlf=true`) are documented and preserved via `pinned_drive_sha256` alongside workspace `sha256_lf`. |
| Stray `.obsidian/` hygiene | Backed up root `d:\Workspace\repos\procurements\.obsidian\` to conversation scratch and removed it. Only the two vaults contain `.obsidian/`. |
| Curated vault counts | **121 curated notes** (`82` in `10_Knowledge/`, `22` in `20_Playbooks_and_Tools/`, `17` in `30_Cases/`), **116 source records** in `40_Sources/`, **7 `.base` views**, and **6 `.canvas` maps**. Zero legacy YAML relation keys remain. |
| Static verification | `verify_vault.py` exited `0` with `errors: []`, `warnings: []`, `wikilinks_checked: 3246`, `unresolved_links: 0`, `unresolved_anchors: 0`, and `protected_originals_clean: true`. |
| Decimal arithmetic | Verified `B20_hours` (`300 / 900 = 1/3`), `B06_fx` (`B = 16550`, `C@1.10 = 17730`, `C@0.95 = 16185`), `CASE-VN-DAIRY-01` (usable unit costs, contributions, troughs, Peak Funding, flex bridge `15M VND`, cold hold `1M VND`), and core `VAL*` cases. |
| Graphify 0.9.130 | Hybrid 6-chunk semantic discovery covered 121/121 files (161 candidate inferred edges, 18 hyperedges). Curated directed build produced **222 nodes**, **413 directed edges** (`387 EXTRACTED`, `26 INFERRED`), **14 communities**, and **0 isolated nodes**. `Relation_Review.csv` holds **133 reviewed routes**. Master Canvas covers 100% of `Relation_Review.csv`. `rebuild_graph.py` reproduced 222 nodes and 413 edges in a clean folder. |
| `lookup.py` CLI | Verified `search "dự báo dòng tiền 13 tuần"` (0 quote artifacts), `open S-B17 --at L23-L33`, `open S-WB-TCO --at "TCO!C23:F23"`, `open S-MGMT-V3 --at L555-L577`, denial on `"../../assessor_key"` (exit `2`), and 3 cross-domain `relate` paths (`K-TCO` → `PM-MOQ-DISCOUNT` → `KM-BATCH-CASH` → `KM-CASH-FORECAST` [EXTRACTED], `K-INVOICE-MISMATCH` → `PM-COLD-HOLD` → `KM-RECON-CONTROLS` [EXTRACTED], `K-PERFORMANCE` → `PM-OPS-CADENCE` → `K-OPERATING-HANDOVER` [INFERRED 0.85]). |
| Live Obsidian CLI | Connected to running Obsidian desktop (`Procurement Knowledge Vault`). After fixing `%2C`/`%26` encoding in `Remote Lookup.md` and adding `.canvas` extensions to 3 Canvas wikilinks, `unresolved` reported **`No unresolved links found.`** Opened `Management_and_KPIs.base`, `P2P_to_O2C_Bridges.base`, and all 3 new/rebuilt Canvases with `dev:errors` = **`No errors captured.`** Bilingual searches (`dự báo dòng tiền`, `FEFO`, `K08c`, `E08`, `CASE-VN-DAIRY-01`) and bridge backlinks (`18`, `9`, `10`) succeeded. |
| ASD-STE100 lint | Ran `ste-lint.py` on the 8 new curated notes, 4 enriched bridge notes, and the Management audit report (6,856 words). Hard structural rules (semicolons, phrasal verbs, marketing adjectives, nominalizations) reported **0 violations** after fixing semicolons in `CM-ROLE-BENCHMARK` and the audit report. Initial full run flagged 71 advisory/citation-line items (long table/citation sentences, passive voice, synonym rotation between `check`/`verify`/`confirm`). |

## Nov 28 Health Findings Resolution

1. **B20 / B05 routing (`START_HERE.md`)** — Resolved. Routed B20 (`S-B20`) to `Record evaluation evidence and moderation` and added a separate B05 (`S-B05`) → `Run the R3 TCO learner workbook` row.
2. **B20 calendar vs person-hours (`300 / 900 = 1/3`)** — Resolved. Added arithmetic callout in `10_Knowledge/Normalize supplier offers before comparing price.md` and `40_Sources/S-B20.md`. Original `B20_lesson.md` remains untouched.
3. **SG2 & `C-PROC-DEC-01` Mandate relation labels (`Relation_Review.csv`)** — Resolved. `K-RFX` → `K-RFX-FREEZE` uses `constrains` (SG2 pre-release approval). `K-RECOMMEND` → `K-NEGOTIATION-MANDATE` uses `uses_input` (distinct `C-PROC-DEC-01` mandate).
4. **Source line locators (`S-CASE-BASE`, `S-B06`)** — Resolved. Added `#Lines 40` / `#Lines 67` in `40_Sources/S-CASE-BASE.md` linked from `NG-27` / `NS-27`, and updated `C-B06-FX095` → `K-FX` to `L48-L55`.
5. **Payee/bank verification locator (`S-C18`)** — Resolved. Linked `S-C18#Lines 45` and `#Lines 53` directly on the bank verification sentence in `20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice.md`.
6. **Codex catalog URLs (`P-CODEX-*`)** — Resolved. Updated `P-CODEX-EGG`, `P-CODEX-MILK`, and `P-CODEX-VEG` (and `Source_Index.jsonl`) to `https://codex.fao.org/codex-texts/find-a-codex-text` with search codes `CXC 15-1976`, `CXC 57-2004`, and `CXC 53-2003`.

## Historical Baseline (`2026-11-24.163e51433773`)

Earlier revision `2026-11-24.163e51433773` covered 79 curated notes, 104 source records, 155 graph nodes, 196 edges, and 19 communities across Procurement A–C, including Drive remote connector and LibreOffice workbook QA checks. That evidence remains archived in [Retrieval Comparison](Retrieval%20Comparison.csv), [Remote readback](Remote%20Client%20Readback.json), and [Independent local answers](Local%20Client%20Answers.json).

## Remaining Evidence Limits

- Google Drive remote connector re-sync of the new 2026-12-22 revision was not executed in this local workspace session.
- Formula-driven Excel workbooks for the 18 `Template_Fields_V3.csv` blueprints remain in the trigger-based secondary backlog.
- Learner progress and G1–G5 competence assessments remain `UNASSESSED` until real attempts are submitted and scored.

[File and link checks](Static%20Verification.json) · [Native app checks](Native%20Obsidian%20Readback.json) · [[99_Maintenance/Workbook Verification|Workbook verification]] · [Material calculations](Material%20Calculations.json) · [[99_Maintenance/Source Review|Source review]] · [Public source text fingerprints](Public%20Reference%20Readback.json) · [[99_Maintenance/Refresh|Refresh]] · [Delivery manifest](Delivery%20Manifest.json)
