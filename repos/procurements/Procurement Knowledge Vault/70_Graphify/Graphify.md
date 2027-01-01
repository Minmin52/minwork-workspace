# Graphify

Revision **2026-12-22.85e7695ba015** contains **222 nodes**, **413 directed edges**, and **14 communities** with zero isolated nodes. It integrates all 121 curated notes (Procurement A–C and Management M01–M10 plus P2P–O2C bridges) and 101 cited source nodes. `Relation_Review.csv` records **133 reviewed routes**. Every edge carries provenance (`EXTRACTED` or `INFERRED`), review status, and source locator.

- Confidence split: **387 `EXTRACTED`** and **26 `INFERRED`** (reviewed cross-domain analogies and Part D bridge inferences).
- Health fixes applied: `K-RFX` → `K-RFX-FREEZE` uses `constrains` (SG2 approval), `K-RECOMMEND` → `K-NEGOTIATION-MANDATE` uses `uses_input` (distinct `C-PROC-DEC-01` mandate), and `C-B06-FX095` → `K-FX` cites `S-B06` `L48-L55`.

## Query and confirm

Use `lookup.py` to trace directed paths between stable record IDs. Open `Node_Map.csv` and `Relation_Review.csv` to inspect exact scope reasons. Reopen the cited source before making a decision.

- Requirements through approved evaluation → [[50_Maps/Requirements to obligations]] · [Requirements Path.txt](Requirements%20Path.txt)
- TCO sensitivity through FX reversal → [[50_Maps/TCO to negotiation]] · [TCO Path.txt](TCO%20Path.txt)
- Contract release through invoice exceptions → [[50_Maps/Contract to payment]] · [Contract Path.txt](Contract%20Path.txt)
- Bank change control query → [Bank Query.txt](Bank%20Query.txt)
- P2P–O2C cash bridge (`K-TCO` → `PM-MOQ-DISCOUNT` → `KM-BATCH-CASH` → `KM-CASH-FORECAST`) → [[50_Maps/P2P to O2C Cash and Perishable Inventory.canvas]] · [P2P_O2C_Cash_Path.txt](P2P_O2C_Cash_Path.txt)
- Part D handover bridge (`K-PERFORMANCE` → `PM-OPS-CADENCE` → `K-OPERATING-HANDOVER`) → [[50_Maps/Operations Cadence and Part D Bridge.canvas]] · [Part_D_Handover_Path.txt](Part_D_Handover_Path.txt)

[Graphify report](graphify-out/GRAPH_REPORT.md) · [interactive HTML](graphify-out/graph.html) · [graph JSON](graphify-out/graph.json) · [native Obsidian export](Graphify%20Obsidian%20Export.zip)

## Method and scope

This revision uses a hybrid Graphify 0.9.130 pipeline:

1. Six parallel deep semantic discovery chunks inspected all 121 curated notes (~48,900 words, zero skipped files).
2. Discovery returned 161 candidate inferred edges and 18 hyperedges.
3. Curators filtered high-signal bridges into `Node_Map.csv` and `Relation_Review.csv` under canonical vault relations (`requires`, `constrains`, `uses_input`, `produces`, `supported_by`, `semantically_similar_to`).
4. `Graph_Input.json` combined all 222 nodes, 133 reviewed routes, and 280 `supported_by` citation edges into a directed graph built with `build_from_json(directed=True, dedup=False)`.
5. Stale intermediate `.graphify_*.json` files were removed from `graphify-out/`.

Earlier historical runs (`2026-11-24.163e51433773`, B05/B06/C03 demo, and Pilot C17 extraction) remain archived in `Pilot/`.

## Reproduce the revision

Use Graphify 0.9.130 with `Graph_Input.json`. Run `rebuild_graph.py` with an empty output directory so Graphify does not block on removed stale nodes.

[Node Map](Node_Map.csv) · [Relation Review](Relation_Review.csv) · [Graph Run](Graph_Run.json) · [Graph Input](Graph_Input.json) · [rebuild script](rebuild_graph.py)

## Representative native commands

```powershell
$cli = "$env:APPDATA\uv\tools\graphifyy\Scripts\graphify.exe"
$py = "$env:APPDATA\uv\tools\graphifyy\Scripts\python.exe"
$graph = 'D:\Workspace\repos\procurements\Procurement Knowledge Vault\70_Graphify\graphify-out\graph.json'
& $cli path k_tco km_cash_forecast --directed --graph $graph
& $cli path k_invoice_mismatch km_recon_controls --directed --graph $graph
& $cli path k_performance k_operating_handover --directed --graph $graph
& $cli query "bank change independent verification" --seed k_bank --graph $graph
& $py -B 'D:\Workspace\repos\procurements\Procurement Knowledge Vault\70_Graphify\rebuild_graph.py' (Join-Path $env:TEMP 'procurement-graph-rebuild')
```
