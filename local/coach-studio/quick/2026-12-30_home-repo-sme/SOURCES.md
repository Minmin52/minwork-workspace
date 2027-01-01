# Sources & Provenance — 2026-12-30_home-repo-sme

| ID | Type | Title | Reference / Revision | Section / Range | Data Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SRC-01 | `local-repo` | Home Repo architecture | `ai-env` @ `18c2586` (main) — `docs/AI-HARNESS.md` | Core principles, profiles and four layers | Verified source |
| SRC-02 | `local-repo` | Workspace registry | `ai-env` @ `18c2586` (main) — `manifests/repos.json` | Enabled entries, including general-english | Verified source |
| SRC-03 | `local-repo` | Discovery and enrollment | `ai-env` @ `18c2586` (main) — `harness/contracts.py` | discover_targets and validate_contract_schema | Verified source |
| SRC-04 | `local-repo` | Contract fields | `ai-env` @ `18c2586` (main) — `harness/schema/repo-harness.schema.json` | Required keys and supported profiles | Verified source |
| SRC-05 | `local-repo` | Read-only evidence tools | `ai-env` @ `18c2586` (main) — `harness/mcp_server.py` | list_domains, search_federated, open_evidence, trace_path, validate_repo | Verified source |
| SRC-06 | `local-repo` | What each command runs | `ai-env` @ `18c2586` (main) — `harness/cli.py` | cmd_check, cmd_verify_math, cmd_rebuild_library and cmd_doctor | Verified source |
| SRC-07 | `local-repo` | Built-in checks | `ai-env` @ `18c2586` (main) — `harness/math_checks.py` | B2B checks in markets, sales and finance. Cross-repo tests use the dairy case. | Verified source |
| SRC-08 | `local-repo` | Profile-specific validation | `ai-env` @ `18c2586` (main) — `harness/validators.py` | validate_target, vault and studio checks | Verified source |
| SRC-09 | `local-repo` | Common and private tools | `ai-env` @ `18c2586` (main) — `docs/REPO-GROUPS.md` | Apply, Common and Repo | Verified source |
| SRC-10 | `local-repo` | Sync and machine setup | `ai-env` @ `18c2586` (main) — `README.md` | env-sync and CloneMissing | Verified source |
| SRC-11 | `local-repo` | Teaching workspace | `ai-env` @ `18c2586` (main) — `coach-studio/GOAL.md` | Input channels and output storage | Verified source |
| SRC-12 | `local-repo` | Work cycle | `ai-env` @ `18c2586` (main) — `core/skills/workspace-harness/references/cybernetic-loop.md` | Initialize through handoff | Verified source |
| SRC-13 | `local-repo` | Obsidian index | `business-library` @ `0781556` (main) — `Business Library/START_HERE.md` | Domain vaults, five Bases and two Canvases | Verified source |
| SRC-14 | `local-repo` | Federation | `business-library` @ `0781556` (main) — `scripts/build_library.py` | DOMAINS, obs_uri and main | Verified source |
| SRC-15 | `local-repo` | Business handoffs | `business-library` @ `0781556` (main) — `Business Library/80_Canvases/SME_End_to_End_Value_Chain.canvas` | Four domain nodes and three handoffs | Verified source |
| SRC-16 | `local-repo` | Case map | `business-library` @ `0781556` (main) — `Business Library/80_Canvases/Case_Financial_Reconciliation_Flow.canvas` | B2B row, three linked domains | **[SIMULATED DATA]** |
| SRC-17 | `local-repo` | PF-G2-CASH-STRESS | `finance` @ `5dbdd92` (main) — `Finance Knowledge Vault/20_Playbooks_and_Tools/Run Gate G2 CCC and B2B deposit liquidity stress test.md` | Produces CF-B2B-SVC-FIN. Verified by the local Graphify trace at revision 2026-12-30.fc2c2cad1a7f. | Verified source |
| SRC-18 | `local-repo` | Graphify evidence lookup | `finance` @ `5dbdd92` (main) — `Finance Knowledge Vault/00_Indexes/lookup.py` | Lookup.relate, line 248. Graphify code index commit matched the local HEAD. | Verified source |
| SRC-19 | `local-repo` | KM-CASH-FORECAST | `procurements` @ `b319dc5` (main) — `Procurement Knowledge Vault/10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks.md` | M03, K03. Settlement dates and daily lows | Verified source |
| SRC-20 | `local-repo` | DM-CASH-REVIEW | `procurements` @ `b319dc5` (main) — `Procurement Knowledge Vault/20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review.md` | M03, E03. Weekly actions and owners | Verified source |
| SRC-21 | `local-repo` | CM-B2B-SVC-GTM | `markets` @ `adbd17c` (main) — `Market Knowledge Vault/30_Cases/B2B cold-chain QA service buying center and 120-day funding gap case.md` | Scope, buying center and first receipt | **[SIMULATED DATA]** |
| SRC-22 | `local-repo` | CS-B2B-SVC-SALES | `sales` @ `b201868` (main) — `Sales Knowledge Vault/30_Cases/B2B cold-chain QA service deposit and NRR cohort case.md` | Upfront payment and cash needs | **[SIMULATED DATA]** |
| SRC-23 | `local-repo` | CF-B2B-SVC-FIN | `finance` @ `5dbdd92` (main) — `Finance Knowledge Vault/30_Cases/B2B cold-chain QA service accrual vs cash and interest case.md` | Gross profit and cumulative cash | **[SIMULATED DATA]** |
| SRC-24 | `local-repo` | CASE-B2B-SVC-GTM-01 | `markets` @ `adbd17c` (main) — `Sources/02_Cases/CASE_B2B_SVC_GTM_01_Dataset.csv` | Rows 2–7, receipts, costs and cumulative cash | **[SIMULATED DATA]** |
| SRC-25 | `local-repo` | CASE-B2B-SVC-SALES-01 | `sales` @ `b201868` (main) — `Sources/02_Cases/CASE_B2B_SVC_SALES_01_Dataset.csv` | Rows 2–7, two receipt schedules | **[SIMULATED DATA]** |
| SRC-26 | `local-repo` | CASE-B2B-SVC-FIN-01 | `finance` @ `5dbdd92` (main) — `Sources/02_Cases/CASE_B2B_SVC_FIN_01_Dataset.csv` | Rows 2–7, gross profit and cumulative cash | **[SIMULATED DATA]** |
| SRC-27 | `local-repo` | Obsidian finance card | `business-library` @ `0781556` (main) — `Business Library/50_Cases/FINANCE-CF-B2B-SVC-FIN.md` | Pinned revision and canonical link | **[SIMULATED DATA]** |
| SRC-28 | `local-repo` | CLI invocation | `ai-env` @ `18c2586` (main) — `scripts/env-harness.ps1` | Actions, Repo and NoTelemetry | Verified source |
| SRC-29 | `local-repo` | Controller scope | `ai-env` @ `18c2586` (main) — `harness.json` | Downstream handshakes | Verified source |
| SRC-30 | `local-repo` | Studio contract | `ai-env` @ `18c2586` (main) — `coach-studio/harness.json` | Profile and upstream handshakes | Verified source |
| SRC-31 | `local-repo` | Local checkout inventory | `general-english` @ `b843592` (main) — `.` | Root harness.json absent on 2026-12-30. This enabled repo was absent from the detected set. | Verified source |
| SRC-32 | `local-repo` | Shared harness skill | `ai-env` @ `18c2586` (main) — `core/skills/workspace-harness/SKILL.md` | Read-only retrieval and workflow | Verified source |
| SRC-33 | `local-repo` | Home Repo purpose | `ai-env` @ `18c2586` (main) — `GOAL.md` | Workflow groups and acceptance criteria | Verified source |
| SRC-34 | `simulated` | Management stress test | - | Assumed 120 million VND funding limit. Delay only the month 5 receipt to month 6. Vary the advance and the order of receipts and payments. | **[SIMULATED DATA]** |
| SRC-35 | `simulated` | Proposed service-ops repository | - | Illustrative design and pilot. No repository has been created or enrolled. | **[SIMULATED DATA]** |

> Generated by `record_provenance.py`. Do not invent figures; mark all synthetic classroom inputs as `[SIMULATED DATA]`.
