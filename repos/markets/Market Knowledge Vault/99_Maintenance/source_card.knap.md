---
{{ id | yaml_property:"id" }}
type: "source"
{{ publisher | yaml_property:"publisher" }}
{{ module | yaml_property:"module" }}
{{ eligibility | yaml_property:"eligibility" }}
{{ verification_status | yaml_property:"verification_status" }}
{{ last_verified | yaml_property:"last_verified" }}
tags:
  - source
  - primary-pointer
---

# {{ id }} · {{ title }}

- **Publisher:** {{ publisher }}
- **Publication Date:** {{ publication_date }}
- **Access Date:** {{ access_date }}
- **URL:** [{{ title }}]({{ direct_url }})
- **Verified Locator:** {{ relevant_location }}

## Supported Analytical Scope

{{ supported_claims }}

## Jurisdiction and Usage Limits

{{ limitations }}

- **License Note:** {{ license_or_usage_note }}
