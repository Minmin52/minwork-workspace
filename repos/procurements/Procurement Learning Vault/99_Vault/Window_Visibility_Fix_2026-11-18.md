---
title: "Hidden Obsidian Window Repair"
type: "quality-report"
created: "2026-11-18"
tags: ["procurement", "vault-check"]
---

# Hidden Obsidian Window Repair

The vault had loaded, but the Windows application window was hidden: Visible=false and Minimized=false. The earlier background launch and internal CLI checks had missed the window's display state.

The window was restored and brought to the foreground. After repair, Visible=true and Minimized=false, and its position was within the monitor. A screenshot of the actual Windows screen was checked, rather than relying only on an internal CLI render.

A normal-window launch shortcut was created and tested in the Procurements folder. It opened the correct vault and START_HERE with WindowStyle=1. The window remained visible after the test.

Notes, work, and progress were preserved. The library did not need to be recreated or reimported.

- [[99_Vault/Window_Visibility_Fix_2026-11-18.json|Window state before and after repair]]
- [Original screen capture after repair, preserved outside this vault](file:///D:/Workspace/repos/procurements/Records/Vault_Backups/English_Conversion_2026-11-18/Previous_Language_Evidence/99_Vault/Window_Visibility_Fix_2026-11-18.png)
- [[START_HERE.md|Start here]]
