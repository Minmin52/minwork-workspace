---
id: "K-PERFORMANCE"
type: "method"
domain: "Contract and mobilization"
module: "R7"
aliases: ["KPI", "SLA", "OTIF", "defect rate", "data owner", "missing evidence"]
source_ids: ["S-C13", "S-C09"]
requires: ["[[10_Knowledge/Create an obligation and dependency register]]"]
constrains: ["[[10_Knowledge/Balance operational capacity load against OTIF service targets]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
uses_input: ["[[20_Playbooks_and_Tools/Carry the contract into operating review]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]", "[[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Define a usable supplier performance measure

Define what event, population, denominator, clock, exclusions and evidence owner determine each measure before interpreting it. [[40_Sources/S-C13#Lines 9|S-C13 · 1.0 · L9–L14 · 1. Four different things]] · [[40_Sources/S-C13#Lines 15|S-C13 · 1.0 · L15–L20 · 2. Specify the population and units]]

## Work through it

Set a date and measurement period, authorized source and update process, threshold, exception treatment, and an owner for recheck or escalation. Compute from the eligible population. Preserve missing evidence and zero-eligible periods as explicit states. [[40_Sources/S-C13#Lines 21|S-C13 · 1.0 · L21–L26 · 3. Calculate clocks, not impressions]] · [[40_Sources/S-C13#Lines 27|S-C13 · 1.0 · L27–L32 · 4. Worked example and weak/improved report]] · [[40_Sources/S-C13#Lines 33|S-C13 · 1.0 · L33–L38 · 5. Data ownership and exit]] · [[40_Sources/S-C09#Lines 43|S-C09 · 1.0 · L43–L52 · 6. Define a useful SLA/KPI before calculating it]]

## Check the result

Distinguish an operational metric, an acceptance criterion and a contractual remedy. Show failed and corrected events and support any consequence through its actual authority and terms.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Create an obligation and dependency register|Create an obligation and dependency register]]
- **Constrains:** [[10_Knowledge/Balance operational capacity load against OTIF service targets|Balance operational capacity load against OTIF service targets]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Uses input:** [[20_Playbooks_and_Tools/Carry the contract into operating review|Carry the contract into operating review]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]] · [[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills|Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]
