# Goal

Maintain `business-library` as the federated Obsidian Hub uniting `markets`, `sales`, `procurements`, and `finance` into one searchable library with live `.base` dashboards, `.canvas` value-chain maps, and `obsidian://` deep links back to canonical domain vaults.

## Acceptance Criteria

- Manage the repo under `D:\Workspace\ai-env` via `manifests/repos.json`, `scripts/env-repo.ps1`, and `harness.json`.
- Render catalog cards deterministically via `knap` templates from the four domain repos without duplicating editable facts.
- Expose five validated Obsidian `.base` dashboards and two JSON Canvas Spec 1.0 maps inside `Business Library/`.
- Exclude assessor solutions and private role cards from generated catalogs.
- Record pinned `vault_revision` stamps for all four upstream vaults in `Business Library/00_Indexes/Federated_Catalog.json`.
