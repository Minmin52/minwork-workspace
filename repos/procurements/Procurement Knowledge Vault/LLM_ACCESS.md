# AI access

Pinned revision **2026-12-22.85e7695ba015**. The local workspace vault is `D:\Workspace\repos\procurements\Procurement Knowledge Vault` with project root `D:\Workspace\repos\procurements`. The approved read scope is the note index and explicitly eligible source records. Source reads enforce the registered fingerprint (raw SHA-256 or LF-normalized SHA-256 for Git checkouts) and line or cell scope.

## Search, open, and confirm

1. Search the [knowledge index](00_Indexes/Knowledge_Index.jsonl) by question, alias, note ID, case ID, or source ID.
2. Open the matching note using its vault-relative path.
3. Resolve each source ID in the [source index](00_Indexes/Source_Index.jsonl).
4. Read the original section or sheet/cell range when it is eligible. Check revision and branch.
5. For multi-hop paths, query the current [[70_Graphify/Graphify|Graphify graph]]. Keep relation type, provenance, and review status.
6. Reopen the strongest source to confirm what it supports.
7. State the decision, conditions, source ID, version, locator, and evidence gaps.

## Local file reader and local MCP

The authorized read-only lookup operations are `search`, `open`, and `relate`. `lookup.py` derives project root dynamically from its own path and auto-detects the Graphify CLI. The optional MCP adapter exposes the same operations over local standard I/O. It requires the installed MCP SDK.

```powershell
$python = 'D:\Antigravity\tools\uv-tools\graphifyy\Scripts\python.exe'
$lookup = 'D:\Workspace\repos\procurements\Procurement Knowledge Vault\00_Indexes\lookup.py'
& $python -B -X utf8 $lookup search "dự báo dòng tiền 13 tuần"
& $python -B -X utf8 $lookup open K-RFX
& $python -B -X utf8 $lookup open S-B17 --at L23-L33
& $python -B -X utf8 $lookup open S-WB-TCO --at "TCO!C23:F23"
& $python -B -X utf8 $lookup open S-MGMT-V3 --at L555-L577
& $python -B -X utf8 $lookup relate K-TCO KM-CASH-FORECAST
& $python -B -X utf8 $lookup relate K-INVOICE-MISMATCH KM-RECON-CONTROLS
& $python -B -X utf8 $lookup relate K-PERFORMANCE K-OPERATING-HANDOVER
```

[MCP configuration example](00_Indexes/MCP_Client_Config.json) · [Verification and client tests](99_Maintenance/Verification.md)

## Remote Drive client

The [Markdown remote index](00_Indexes/Remote%20Lookup.md) exposes all 121 scoped note IDs and source mappings for clients that render JSONL as an attachment.

Use the authenticated project folder and its `Procurement Knowledge Vault` subfolder. Open the pinned `Revision.json` record and both index files. Restrict search to the vault and the exact indexed allowed originals. Resolve an original using its observed Drive URL, parent folder, and exact filename. Verify content and source revision rather than accepting a search hit alone.

[Authenticated project folder](https://drive.google.com/drive/folders/1jEBTQYEdNR1cNv2Iw1uYcSyFGi05OZEA) · [[99_Maintenance/Access Boundaries|Access boundaries]]

## Upload-only clients

Use the [B06 approved retrieval sample](00_Indexes/B06%20Approved%20Retrieval%20Sample.zip) when permitted. It contains a scoped note index, the authorized B06 excerpt at original line positions, and exact workbook input and QA cell evidence. For Management V3 checks, attach the approved subset of `S-MGMT-V3`, `S-MGMT-METRICS`, or `S-MGMT-CASES`. Verify that the client cites source ID, edition, locator, and case.

[Remote retrieval evidence](99_Maintenance/Remote%20Client%20Readback.json) · [Independent local client answers](99_Maintenance/Local%20Client%20Answers.json)
