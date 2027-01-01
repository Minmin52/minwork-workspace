# Goal

Build and maintain `markets` as a governed domain repo for external business environments, market analysis, and commercial Go-To-Market strategy. Serve two linked workloads: teaching deliverables authored through `coach-studio` and read-only evidence retrieval for the future Multi-Agent SME Harness.

## Acceptance Criteria

- Manage the repo under `D:\Workspace\ai-env` via `manifests/repos.json` and `scripts/env-repo.ps1`.
- Cover three connected layers across six modules (`MK01` to `MK06`):
  1. Macro environment, legal rules, industry structure, and profit pools (`MK01` to `MK02`).
  2. Market sizing (`TAM`, `SAM`, `SOM`), customer segmentation (`STP`), and B2C or B2B buying behavior (`MK03` to `MK04`).
  3. Value pricing, price waterfalls, trade terms, channel economics, and Go-To-Market gates (`MK05` to `MK06`).
- Connect commercial outputs cleanly to sibling `procurements` Order-to-Cash controls (`M02` receivables, `M03` 13-week cash, `M04` cost-to-serve, `M05` demand planning, and `M06` assortment gates).
- Enforce metric definitions with explicit grain, unit, cutoff window, denominator, source, owner, threshold rule, and action in `Metric_Dictionary_V1.csv`.
- Verify every `[SIMULATED]` case calculation mathematically for both physical goods and service business models.
- Expose read-only AI lookup (`search`, `open`, `relate`) in `Market Knowledge Vault/00_Indexes/lookup.py` to verify SHA-256 hashes and block assessor paths.
- Audit authored English rules and vault notes with `ste-lint.py` at zero hard violations (excluding the external `ai-env` managed tool-scope footer).
