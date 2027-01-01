---
id: "DOC-GRAPHIFY"
type: "reference"
domain: "AI access"
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Graphify Causal Knowledge Graph

Revision **2026-12-11.demo-v1** models causal dependencies across Procurement commitments, Operations inventory rules, Finance cash controls, and the simulated Vietnam dairy case.

## Query the graph

Use `00_Indexes/lookup.py relate <ORIGIN_ID> <TARGET_ID>` to trace directed causal hops and inspect reviewed evidence from `Relation_Review.csv`.

- From supplier `TCO` and `MOQ` to batch `Peak Funding`: `INT-TCO-MOQ` → `INT-CASH-PEAK`
- From periodic replenishment to invoice `Payment Hold`: `INT-REPLENISH-FEFO` → `INT-P2P-HOLD`
- From `P2P` commitments to `O2C` flexible budget bridge: `INT-P2P-O2C` → `INT-BUDGET-BRIDGE`

## Generated graph artifacts

- [Interactive HTML Graph](graphify-out/graph.html)
- [Graphify Audit Report](graphify-out/GRAPH_REPORT.md)
- [Portable Graph JSON](graphify-out/graph.json)
- [Node Map CSV](Node_Map.csv) · [Relation Review CSV](Relation_Review.csv) · [Rebuild Script](rebuild_graph.py)

## Rebuild the graph

Run `rebuild_graph.py` with the pinned Graphify library path to reproduce `graph.json`, `GRAPH_REPORT.md`, and `graph.html` deterministically.

```powershell
$env:PYTHONPATH = 'D:\saigo\Projectless Data\tools\graphify\Lib\site-packages'
python -B -X utf8 'D:\Workspace\repos\procurements\Integration_Demo_P2P_O2C\Integrated_P2P_O2C_Vault\70_Graphify\rebuild_graph.py'
```
