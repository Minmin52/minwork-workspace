# Business Library Guide

Use this repository as the master Obsidian index across all four SME business repositories: `markets`, `sales`, `procurements`, and `finance`.

## Quick Commands

```powershell
python -B D:\Workspace\repos\business-library\scripts\build_library.py
pwsh -NoProfile -File D:\Workspace\ai-env\scripts\env-harness.ps1 Check -Repo business-library
```

## Layout

| Folder | Role |
| --- | --- |
| `templates/` | `knap` Markdown templates for domains, modules, KPIs, records, and sources. |
| `scripts/build_library.py` | Deterministic generator reading upstream domain indexes and CSV dictionaries. |
| `Business Library/` | Federated Obsidian vault with `.base` dashboards, `.canvas` maps, and `obsidian://` links. |
| `Records/` | Delivery history and verification snapshots. |
