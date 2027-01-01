---
name: business-library-workflows
description: >-
  Workflows for the federated Business Library Obsidian Hub. Use when
  regenerating cross-domain catalogs with knap, updating .base dashboards, or
  maintaining SME value-chain .canvas maps.
---

# Business Library Workflows

Read [references/library-sync-and-obsidian.md](./references/library-sync-and-obsidian.md) before rebuilding or editing hub views.

## Guardrails

- Never edit domain facts inside generated cards. Update the source repo first, then rerun `scripts/build_library.py`.
- Keep assessor solutions and private role cards out of the hub.
- Preserve `[SIMULATED]` labels and pinned `vault_revision` stamps.
