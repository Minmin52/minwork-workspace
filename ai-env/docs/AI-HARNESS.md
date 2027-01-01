# Home-Repo AI Harness Architecture (`ai-env`)

`D:\Workspace\ai-env` governs all active repositories and sub-workspaces as one deterministic **Agent Harness** (`Agent = Model + Harness`).

## Core Principles

1. **Progressive-Disclosure Map (`AGENTS.md`):** Keep every repository `AGENTS.md` within `100` lines. Route agents to `GOAL.md`, rolling `<= 2 KB` handoffs, repo-scoped skills, and vault indexes instead of bloated prompts.
2. **Deterministic Enforcement Over Prose:** Check every structural, linguistic, link, Obsidian, hash, security, and math rule with Python validators that return structured remediation JSON (`code`, `repo`, `file`, `violated_invariant`, `why`, `fix_command_or_edit`).
3. **Sandboxed Evidence Retrieval:** Query domain knowledge through the read-only `workspace-harness` MCP server (`D:\Workspace\ai-env\harness\mcp_server.py`) with SHA-256 checks and `DENIED_PATH` protection blocking assessor keys.
4. **Closed Cybernetic Loop & Telemetry:** Run `Initialize -> Retrieve -> Plan -> Act -> Check/VerifyMath -> Self-Correct -> Handoff` and record run summaries in machine-local `D:\Antigravity\cache\harness\telemetry.jsonl`.

## Three Profile Tiers (Plus Controller)

| Profile | Enrolled Targets | Enforced Invariants |
| --- | --- | --- |
| `harness-controller` | `ai-env` | `AGENTS.md <= 100` lines, `HANDOFF <= 2048` B, MCP definitions, schema files, `packages.json` |
| `sme-domain` | `markets`, `sales`, `procurements`, `finance` | Budgets, `ste-lint.py == 0`, links, `.base`/`.canvas`, `Revision.json` SHA-256, `DENIED_PATH`, Graphify `0` dangling, math checks |
| `sme-hub` | `business-library` | Budgets, `ste-lint.py == 0`, links, `.base`/`.canvas`, `Federated_Catalog.json` & upstream revision stamps |
| `curriculum-vault` | `general-english` | Budgets, `0` broken links, exact `302` authored vault `.md` notes (`+1` `GRAPH_REPORT.md`), `Vault Audit/verify_check_rules.py` (`6/6`) |
| `delivery-studio` | `ai-env/coach-studio` | Budgets, `60-30-10` color tokens (`#FAF9F6`, `#FFFFFF`, `#1B365D`, `#B34A1C`), Office verifier scripts |

## Four Architectural Layers

1. **Contracts:** `harness/schema/repo-harness.schema.json` + root `harness.json` in every target (placed outside `English Knowledge Vault/` in `general-english`).
2. **Verifier Engine:** `scripts/env-harness.ps1` (`Check`, `VerifyMath`, `RebuildLibrary`, `Doctor`) calling `harness/cli.py`.
3. **Unified MCP Server:** `workspace-harness` registered in `core/mcp/servers.json` for Antigravity and Codex exposing `harness_list_domains`, `harness_search`, `harness_open_evidence`, `harness_trace_path`, and `harness_validate_repo`.
4. **Orchestration & Workflows:** `Common`-scoped `workspace-harness` skill (`core/skills/workspace-harness/`) plus `harness/workflows/` scripts.

## Commands

```powershell
pwsh -NoProfile -File D:\Workspace\ai-env\scripts\env-harness.ps1 Doctor
pwsh -NoProfile -File D:\Workspace\ai-env\scripts\env-harness.ps1 Check -Repo all
pwsh -NoProfile -File D:\Workspace\ai-env\scripts\env-harness.ps1 VerifyMath -Repo all
pwsh -NoProfile -File D:\Workspace\ai-env\scripts\env-harness.ps1 RebuildLibrary
```