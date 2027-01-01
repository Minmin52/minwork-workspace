# AI Access Guide

The local vault path is `D:\Workspace\repos\finance\Finance Knowledge Vault` with repo root `D:\Workspace\repos\finance`. Read operations enforce SHA-256 hashes, line bounds, and denied-path filters.

## Retrieval Workflow

1. Search `00_Indexes/Knowledge_Index.jsonl` by question, alias, note ID, metric ID, case ID, or source ID.
2. Open the matched note via `lookup.py open <ID>`.
3. Resolve each cited source ID in `00_Indexes/Source_Index.jsonl`.
4. Run `lookup.py relate <ORIGIN_ID> <TARGET_ID>` to trace directed paths in [[70_Graphify/Graphify|Graphify]].
5. Report the financial control, jurisdiction limit (`IFRS` vs `VAS`), source ID, and `[SIMULATED]` status.

## Command Examples

```powershell
$python = 'D:\Antigravity\tools\uv-tools\graphifyy\Scripts\python.exe'
$lookup = 'D:\Workspace\repos\finance\Finance Knowledge Vault\00_Indexes\lookup.py'
& $python -B -X utf8 $lookup search "Account 521 rebate e-invoice"
& $python -B -X utf8 $lookup open KF-ACCRUAL-REV
& $python -B -X utf8 $lookup open S-FIN-METRICS --at L1-L13
& $python -B -X utf8 $lookup relate KF-ACCRUAL-REV PF-TAX-EINVOICE
```

See [MCP_Client_Config.json](00_Indexes/MCP_Client_Config.json) for local standard I/O MCP registration.
