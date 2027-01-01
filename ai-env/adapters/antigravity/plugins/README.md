# Custom Antigravity Plugins

Place your custom Antigravity plugins in this directory using the following structure:

```text
adapters/antigravity/plugins/
└── <plugin-name>/
    ├── plugin.json
    ├── mcp_config.json    (optional)
    ├── hooks.json         (optional)
    ├── rules/AGENTS.md    (optional)
    └── skills/<name>/SKILL.md (optional)
```

The `render-configs.ps1` script automatically registers this directory in `~/.gemini/config/plugins.json` so Antigravity detects it on both `minwork` and `oaoa`.
