# AI Access Guide

The local vault path is `D:\Workspace\repos\markets\Market Knowledge Vault` with repo root `D:\Workspace\repos\markets`. Read operations enforce registered SHA-256 hashes, line bounds, and denied-path filters.

## Retrieval Workflow

1. Search `00_Indexes/Knowledge_Index.jsonl` by question, alias, note ID, metric ID, case ID, or source ID.
2. Open the matched note via `lookup.py open <ID>`.
3. Resolve each cited source ID in `00_Indexes/Source_Index.jsonl`.
4. Read eligible local blueprint sections by line range (`--at L1-L40`) to check exact definitions and formulas.
5. Run `lookup.py relate <ORIGIN_ID> <TARGET_ID>` to trace directed multi-hop causal paths in [[70_Graphify/Graphify|Graphify]].
6. Report the commercial decision, conditions, source ID, locator, `[SIMULATED]` status, and `procurements` handover impact.

## Command Examples

```powershell
$python = 'D:\Antigravity\tools\uv-tools\graphifyy\Scripts\python.exe'
$lookup = 'D:\Workspace\repos\markets\Market Knowledge Vault\00_Indexes\lookup.py'
& $python -B -X utf8 $lookup search "price waterfall rebate"
& $python -B -X utf8 $lookup open KM-PRICE-WATERFALL
& $python -B -X utf8 $lookup open S-MKT-METRICS --at L1-L13
& $python -B -X utf8 $lookup relate KM-SOM-ADAMS PM-G3-O2C-HANDOVER
```

See [MCP_Client_Config.json](00_Indexes/MCP_Client_Config.json) for optional local standard I/O MCP registration.
