---
{{ id | yaml_property:"id" }}
type: "source"
{{ domain | yaml_property:"domain" }}
{{ repo | yaml_property:"repo" }}
{{ publisher | yaml_property:"publisher" }}
{{ eligibility | yaml_property:"eligibility" }}
{{ vault_revision | yaml_property:"vault_revision" }}
tags:
  - source
  - {{ domain }}
---

# {{ id }} · {{ title }}

- **Publisher:** {{ publisher }}
- **Version:** {{ version }}
- **Eligibility:** `{{ eligibility }}`
- **Domain:** `{{ domain }}` · [Open in {{ vault_name }}]({{ obsidian_url }})
{% if url %}- **Public URL:** [{{ title }}]({{ url }}){% endif %}
