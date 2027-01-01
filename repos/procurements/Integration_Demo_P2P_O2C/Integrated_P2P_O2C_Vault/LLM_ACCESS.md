---
id: "DOC-LLM-ACCESS"
type: "reference"
domain: "AI access"
review_status: "source_checked"
last_verified: "2026-12-11"
---

# AI Access and Lookup Protocol

Pinned revision: **2026-12-11.demo-v1**. This protocol mirrors `Procurement Knowledge Vault/LLM_ACCESS.md` for read-only retrieval across integrated Procurement and Management notes.

## Retrieval workflow

1. Search `00_Indexes/Knowledge_Index.jsonl` by work question, alias, note ID, KPI ID, or source ID.
2. Open the matched note using its vault-relative path.
3. Resolve every cited `source_id` in `00_Indexes/Source_Index.jsonl` and check the SHA-256 hash against the staged or original file.
4. Query `70_Graphify/graphify-out/graph.json` to trace causal links across Procurement, Operations, and Finance.
5. State the decision rule, scope limits, source ID, line locator, and simulation label in the final answer.

## Local CLI commands

Run the read-only lookup tool with Python 3.14 and the pinned Graphify library path.

```powershell
$env:PYTHONPATH = 'D:\saigo\Projectless Data\tools\graphify\Lib\site-packages'
$lookup = 'D:\Workspace\repos\procurements\Integration_Demo_P2P_O2C\Integrated_P2P_O2C_Vault\00_Indexes\lookup.py'
python -B -X utf8 $lookup search "protection period shelf life"
python -B -X utf8 $lookup open INT-REPLENISH-FEFO
python -B -X utf8 $lookup open S-EXT-MIT-INV --at L44-L51
python -B -X utf8 $lookup relate INT-TCO-MOQ INT-CASH-PEAK
```

## Access boundaries

- `lookup.py` enforces read-only file access inside approved roots and checks SHA-256 digests before reading source lines.
- All records in `30_Cases/` carry a `SIMULATED` label and never authorize real orders or payments.
- Check [[99_Maintenance/Verification_and_STE100_Report|Verification and STE100 Audit]] for the latest test outputs.
