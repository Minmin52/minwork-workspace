---
{{ id | yaml_property:"id" }}
type: "module"
{{ domain | yaml_property:"domain" }}
{{ repo | yaml_property:"repo" }}
{{ module | yaml_property:"module" }}
{{ note_count | yaml_property:"note_count" }}
{{ vault_revision | yaml_property:"vault_revision" }}
tags:
  - module
  - {{ domain }}
---

# {{ id }} · {{ domain }} / {{ module }}

- **Domain:** `{{ domain }}`
- **Module Code:** `{{ module }}`
- **Indexed Notes:** `{{ note_count }}`
- **Open Domain Vault:** [{{ vault_name }}]({{ obsidian_url }})
