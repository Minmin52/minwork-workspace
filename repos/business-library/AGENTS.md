# Business Library

## Continuity and Language
- Read [.agents/HANDOFF.md](.agents/HANDOFF.md) and [GOAL.md](GOAL.md) before you plan edits.
- Keep [.agents/HANDOFF.md](.agents/HANDOFF.md) in English within a 2 KB rolling limit. Record finished milestones in `Records/Delivery_History.md`.
- Write repository files, templates, scripts, commits, and vault docs in English under ASD-STE100 rules.
- Reply in clear Vietnamese when prompted in Vietnamese. Keep exact English terms, IDs, and filenames.

## Scope and Single Source of Truth
- Act as the federated Obsidian Hub aggregating `markets`, `sales`, `procurements`, and `finance`.
- Never edit domain facts, KPI formulas, or `[SIMULATED]` numbers directly inside generated cards under `Business Library/10_Domains/` to `60_Sources/`. Edit the source domain repo, then rerun `scripts/build_library.py`.
- Link back to original canonical notes using `obsidian://open?vault=<Vault>&file=<Path>` deep links.

## Folders and Harness
- Root guide: [START_HERE.md](START_HERE.md).
- Generator: `scripts/build_library.py` using `knap` templates in `templates/`.
- Obsidian hub vault: [Business Library](<Business Library/START_HERE.md>).
- Contract file: [harness.json](harness.json). Verify edits with `D:\Workspace\ai-env\scripts\env-harness.ps1 Check -Repo business-library`.

## Hard Guardrails
- Never copy assessor solutions, grading rubrics, or private role cards into the federated hub.
- Preserve `[SIMULATED]` labels and pinned `vault_revision` stamps on every rendered card.
- Ask user confirmation before adding external domain sources directly to the hub.

## Workflow Playbooks
- Load the repo-scoped `business-library-workflows` skill before regenerating catalogs, editing `.base` views, or updating `.canvas` maps.

<!-- BEGIN AI-ENV TOOL SCOPE -->
## Tool Scope (`ai-env`)
- Ask `Common` vs `Repo` scope before adding any skill/plugin; manage via `env-repo.ps1 Install|Capture|Apply` and keep credentials out of Git.
<!-- END AI-ENV TOOL SCOPE -->
