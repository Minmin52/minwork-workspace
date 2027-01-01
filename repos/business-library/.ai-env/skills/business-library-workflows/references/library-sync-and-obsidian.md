# Library Sync and Obsidian Hub Checks

1. Run `python -B D:\Workspace\repos\business-library\scripts\build_library.py` after any upstream vault rebuild.
2. Check `.base` YAML syntax and `.canvas` JSON Spec 1.0 edge endpoints via `D:\Workspace\ai-env\scripts\env-harness.ps1 Check -Repo business-library`.
3. Never write credentials or absolute `C:` paths into hub cards.
