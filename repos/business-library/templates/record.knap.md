---
{{ id | yaml_property:"id" }}
{{ record_type | yaml_property:"type" }}
{{ domain | yaml_property:"domain" }}
{{ repo | yaml_property:"repo" }}
{{ module | yaml_property:"module" }}
{{ case_id | yaml_property:"case_id" }}
{{ vault_revision | yaml_property:"vault_revision" }}
tags:
  - {{ record_type }}
  - {{ domain }}
---

# {{ id }} · {{ title }}

- **Domain / Module:** `{{ domain }}` · `{{ module }}`
- **Canonical Vault:** [Open in {{ vault_name }}]({{ obsidian_url }})
- **Pinned Revision:** `{{ vault_revision }}`
{% if case_id %}- **Case ID:** `{{ case_id }}` (`[SIMULATED]`){% endif %}

## Summary

{{ summary }}
