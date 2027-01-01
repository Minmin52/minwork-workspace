# `ai-env` — Shared LLM Environment (`minwork` ↔ `oaoa`)

This repository is the Single Source of Truth (SSOT) for shared LLM environments on native Windows (`D:\Workspace`). It synchronizes skills, rules, memory, plugins, MCP servers, SOPS secrets, and tool manifests between desktop `minwork` and laptop `oaoa`.

- Supports both: **Google Antigravity** (`~/.gemini/config`) and **OpenAI Codex CLI** (`~/.codex`)
- Combines: **Private Git (`ai-env` + `repos`)** + **Syncthing P2P (`local` + `scratch`)** + **Tailscale (OpenSSH + Windows RDP)**

Try packaging and updating a skill group across both tools first with the [`repo-continuity` pilot](./pilot/README.md).

Use [`env-repo`](./docs/REPO-GROUPS.md) to select common tools in `ai-env` and private tools for each repository. `Apply` merges both manifests and configures workspace scope for the selected client.

---

## 1. Standard Directory Structure on Both Machines

```text
D:\Workspace\
├── ai-env\            # This repo (Private Git)
├── repos\             # All Git project code
├── local\             # Non-Git local projects, docs, project .env files (Syncthing P2P)
└── scratch\           # Experiments, quick notes (Syncthing P2P)
```

---

## 2. First-Time Setup on Primary Desktop `minwork`

### Step 1: Move the repo to `D:\Workspace\ai-env` and initialize Private Git
```powershell
New-Item -ItemType Directory -Path D:\Workspace -Force | Out-Null
# Move this ai-env folder into D:\Workspace\ai-env
cd D:\Workspace\ai-env
git init
git add .
git commit -m "chore: initial ai-env workspace setup"
```
Create a private repository on GitHub (for example, `ai-env`) and push it:
```powershell
gh repo create ai-env --private --source=. --remote=origin --push
```

### Step 2: Run `env-bootstrap` to install tools, create directories, and link Antigravity + Codex

> **PowerShell Execution Policy note (run once per Windows machine):**
> If Windows reports *"running scripts is disabled on this system"*, run the following command first:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

```powershell
# Run a dry-run first to preview actions:
.\scripts\env-bootstrap.ps1 -DryRun

# Run for real (install winget/npm packages, create D:\Workspace\{repos,local,scratch}, link Junction & render configs):
.\scripts\env-bootstrap.ps1
```
Open a new terminal so `env-sync`, `env-handoff`, `env-bootstrap`, `env-render`, and `cdw` work automatically.

> **Migrating existing configs on `minwork`:** If `~/.codex/skills` or `~/.gemini/config/skills` already contains skills, `env-bootstrap` automatically backs up `~/.codex/skills` to `~/.codex/skills.bak.<timestamp>` (without deleting data). Copy the skill folders you want to keep into `D:\Workspace\ai-env\core\skills\` to synchronize them across both machines.

### Step 3: Configure SOPS + Age for API keys & MCP tokens
```powershell
# 1. Create the Age key directory and generate a key once
New-Item -ItemType Directory -Path "$env:USERPROFILE\.config\sops\age" -Force | Out-Null
age-keygen -o "$env:USERPROFILE\.config\sops\age\keys.txt"

# 2. Get the Public Key (the line starting with age1...)
Get-Content "$env:USERPROFILE\.config\sops\age\keys.txt" | Select-String "public key"

# 3. Create secrets\.sops.yaml from the template and paste the Public Key
Copy-Item .\secrets\.sops.yaml.example .\secrets\.sops.yaml
notepad .\secrets\.sops.yaml

# 4. Create and edit the encrypted secrets file
$env:SOPS_AGE_KEY_FILE = "$env:USERPROFILE\.config\sops\age\keys.txt"
Copy-Item .\secrets\secrets.example.yaml .\secrets\secrets.enc.yaml
sops --encrypt --in-place .\secrets\secrets.enc.yaml

# From now on, run this command whenever you want to edit or add an API key:
sops .\secrets\secrets.enc.yaml
```
> **Important:** Back up `%USERPROFILE%\.config\sops\age\keys.txt` in a safe location (Password Manager or USB drive). **Never commit this file to Git.**

### Step 4: Configure Tailscale, OpenSSH Server, Windows RDP & Syncthing
See detailed copy-paste instructions in [docs/REMOTE-SETUP.md](./docs/REMOTE-SETUP.md).

---

## 3. Replicate to Laptop `oaoa` (~15 minutes)

1. Ensure `oaoa` has drive `D:\` (or edit `config.json` if you use a different drive).
2. Install Git (`winget install Git.Git`) and Tailscale (`winget install Tailscale.Tailscale`).
3. Copy only the Age secret key file (`keys.txt`) from `minwork` to:
   `%USERPROFILE%\.config\sops\age\keys.txt` on `oaoa`.
4. Clone the repo and run bootstrap:
   ```powershell
   New-Item -ItemType Directory -Path D:\Workspace -Force | Out-Null
   git clone <private-ai-env-repo-url> D:\Workspace\ai-env
   cd D:\Workspace\ai-env
   .\scripts\env-bootstrap.ps1
   ```
5. Sign in once on `oaoa`: Antigravity, Codex (`codex login`), GitHub (`gh auth login`), Tailscale, and pair Syncthing for `D:\Workspace\local` + `D:\Workspace\scratch`.

---

## Machine-local configuration safety

Share rules and canonical tool definitions through Git, rather than copying whole client profiles. The renderer respects each PC's CODEX_HOME and existing unmanaged MCP IDs. When a local ID conflicts with a shared server, the local definition takes precedence, including disabled entries and nested settings. Review the warning before intentionally migrating the local server to shared management.

Codex config rendering requires Python 3.11 or later on PATH. It parses the unmanaged and generated TOML separately, checks the complete candidate, preserves existing local settings, and backs up a changed config beside the original before atomic replacement. Invalid or ambiguous configs fail without replacement. Never commit local backups or credentials. Run `env-sync -DryRun` before applying changes. Test the regression in disposable profiles with `python -B tests/test_config_guard.py`.

## 4. Daily Commands

| Scenario | Command | Effect |
| :--- | :--- | :--- |
| Open the other machine, pull latest config | `env-sync` | Pull `ai-env`, decrypt SOPS in RAM, re-render Antigravity + Codex, check repos & Syncthing |
| Clone new repos declared in `repos.json` | `env-sync -CloneMissing` | Automatically clone repos missing on the current machine |
| Edit `AGENTS.md`, `MEMORY.md`, or `servers.json` and apply immediately | `env-render` | Re-render local configs without running `git pull` |
| Prepare to switch machines (`minwork` ↔ `oaoa`) | `env-handoff` | Check changes in `ai-env`, all `repos\`, `HANDOFF.md` status, and Syncthing |
| Quickly push WIP code to `wip/<machine>` + push `ai-env` | `env-handoff -AutoCommitEnv -PushWip` | Save a snapshot to the remote so the other machine can pull and continue |
| After adding a new tool to `manifests/packages.json` | `env-bootstrap` | Install new packages and re-sync the environment |
| Check all enrolled repos under the Home-Repo AI Harness | `pwsh -NoProfile -File .\scripts\env-harness.ps1 Doctor` | Verify tools, `harness.json` contracts, STE100, `.base`/`.canvas`, Graphify, and 4-repo math |
| Jump quickly to `D:\Workspace` | `cdw` or `cdw repos` | Change directory to the standard workspace folder |

## 5. Home-Repo AI Harness & Enrolled Repositories

See [docs/AI-HARNESS.md](./docs/AI-HARNESS.md) for the four-layer harness architecture (`harness.json` contracts, `scripts/env-harness.ps1`, read-only `workspace-harness` MCP server, and `Common`-scoped `workspace-harness` skill).

- **SME Domains (`sme-domain`):** `markets`, `sales`, `procurements`, `finance`
- **Federated Hub (`sme-hub`):** `business-library` (`knap`-rendered Obsidian Hub)
- **Curriculum (`curriculum-vault`):** `general-english` (`302` authored vault notes preserved)
- **Studio (`delivery-studio`):** `ai-env/coach-studio` (`60-30-10` Office and slide packaging)
