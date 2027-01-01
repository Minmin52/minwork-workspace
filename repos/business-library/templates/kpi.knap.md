---
{{ id | yaml_property:"id" }}
type: "kpi"
{{ domain | yaml_property:"domain" }}
{{ repo | yaml_property:"repo" }}
{{ module | yaml_property:"module" }}
{{ unit | yaml_property:"unit" }}
{{ source_id | yaml_property:"source_id" }}
{{ vault_revision | yaml_property:"vault_revision" }}
tags:
  - kpi
  - {{ domain }}
---

# {{ id }} · {{ metric_name }}

- **Domain / Module:** `{{ domain }}` · `{{ module }}`
- **Formula:** `{{ formula }}`
- **Grain:** {{ grain }} | **Unit:** {{ unit }}
- **Window / Cutoff:** {{ window_cutoff }}
- **Owner:** {{ owner }}
- **Threshold Rule:** {{ threshold_rule }}
- **Action:** {{ action }}
- **Source:** `{{ source_id }}` · [Open Vault]({{ obsidian_url }})
