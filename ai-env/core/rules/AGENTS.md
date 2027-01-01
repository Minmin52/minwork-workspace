# Global Agent Rules (`minwork`)

## Environment & Storage
- `minwork` runs native Windows with PowerShell as the primary single-machine workstation.
- Layout: `H:\My Drive\WORKSPACE\ai-env` (SSOT), `H:\My Drive\WORKSPACE\repos` (Git repos), `H:\My Drive\WORKSPACE\local` (non-Git deliverables), `H:\My Drive\WORKSPACE\scratch` (temp notes).
- Prefer workspace-relative paths or `H:\My Drive\WORKSPACE\...`.
- Keep machine-local caches and tool binaries outside Git. Ask before writing outside `H:\My Drive\WORKSPACE`.

## Continuity & SSOT
- Before planning edits in a repo, read `AGENTS.md`, `GOAL.md` (if present), and `.agents/HANDOFF.md` (or root `handoff.md`).
- Update the handoff via `handoff-session` (`<= 2 KB` rolling cap) after major milestones.
- Edit shared global rules or memory only in `H:\My Drive\WORKSPACE\ai-env\core\rules\AGENTS.md` and `H:\My Drive\WORKSPACE\ai-env\core\memory\MEMORY.md`, then run `env-render` (or `env-sync`).
- When another machine needs the workspace later, package clean workspace files with `scripts/env-pack.ps1` or share via GitHub rather than running live two-machine sync.

- Sync shared rules and tool definitions, not whole machine profiles. Preserve local paths, logins, and existing MCP settings on each PC.
- Reconcile MCP IDs before rendering; a machine-local entry wins over a conflicting shared definition. Validate generated TOML in a disposable profile and before an atomic config replacement. Back up changed configs locally. Stop on validation failure.

## Security
- Never write plaintext secrets to Git or portable workspace bundles. Store shared secrets via SOPS + Age in `secrets/secrets.enc.yaml` and reference `${SECRET_NAME}` in MCP templates.
- Never commit or pack `.env`, `~/.codex/auth.json`, or Age `keys.txt`.

## Language & Explanations (STE100)
- Reply in Vietnamese only when prompted in Vietnamese or requested. Write all files, code comments, commits, docs, plans, artifacts, and handoffs in 100% English unless localized end-user copy is requested.
- Explain topics in English or Vietnamese with STE100 clarity: active voice, simple tenses, one idea per sentence (`<=25` words description, `<=20` words instruction), `<=3`-word noun clusters, lists for 3+ steps, consistent terms, and no semicolons, phrasal verbs, or filler.
- Load `asd-ste100` only for strict rewrites, prompt or spec disambiguation, or `ste-lint.py` audits.

## Document Research
- For non-plain-text sources (PDF, Office, HTML, EPUB, URLs), convert selectively to temp Markdown via `markitdown-research` and delete temp files when done.
- Ask confirmation before distilling reusable notes into the project vault (or `docs/references/`).
