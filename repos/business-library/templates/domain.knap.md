---
{{ id | yaml_property:"id" }}
type: "domain"
{{ domain | yaml_property:"domain" }}
{{ repo | yaml_property:"repo" }}
{{ vault_name | yaml_property:"vault_name" }}
{{ vault_revision | yaml_property:"vault_revision" }}
tags:
  - domain
  - {{ domain }}
---

# {{ title }}

- **Repository:** `{{ repo }}`
- **Vault:** [Open {{ vault_name }}]({{ obsidian_url }})
- **Pinned Revision:** `{{ vault_revision }}`
- **Indexed Records:** `{{ note_count }}` notes · `{{ source_count }}` sources · `{{ kpi_count }}` KPIs

## Scope

{{ scope }}
