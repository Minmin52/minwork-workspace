---
id: "K-RFX-FREEZE"
type: "control"
domain: "Sourcing and evaluation"
module: "R5"
aliases: ["tender evaluation", "criteria", "weights", "mandatory gate", "pack approval"]
source_ids: ["S-B18", "S-RFX-METHOD"]
requires: ["[[10_Knowledge/Choose RFI, RFQ, or RFP for the open decision]]", "[[10_Knowledge/Confirm decision authority for the whole exposure]]"]
constrains: ["[[10_Knowledge/Score, moderate, and document supplier evaluation]]", "[[10_Knowledge/Trace requirements through offers, minutes, and contract terms]]", "[[10_Knowledge/Route a changed seller offer through the proper gate]]"]
uses_input: ["[[20_Playbooks_and_Tools/Decide if an RFx is ready to send]]", "[[20_Playbooks_and_Tools/Record evaluation evidence and moderation]]"]
produces: ["[[10_Knowledge/Control clarifications, submissions, and late changes]]", "[[10_Knowledge/Score, moderate, and document supplier evaluation]]", "[[10_Knowledge/Trace requirements through offers, minutes, and contract terms]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Freeze a traceable RFx and evaluation method

Require a reviewed request and evaluation method before processing responses. Link every criterion to the requirement, requested response, evidence and evaluation action. [[40_Sources/S-B18#Lines 23|S-B18 · Explicit edition unstated; catalog and byte pin · L23–L36 · 5. Explanation]] · [[40_Sources/S-B18#Lines 37|S-B18 · Explicit edition unstated; catalog and byte pin · L37–L48 · 6. Workflow and roles]]

## Work through it

Define pass/fail conditions separately from scored measures. Record weights and scales, responsibilities and conflicts, allowed clarification, normalization basis, deadline and receipt method. Validate totals and document approval for the issued version. [[40_Sources/S-B18#Lines 49|S-B18 · Explicit edition unstated; catalog and byte pin · L49–L54 · 7. Worked example and document reasoning]] · [[40_Sources/S-RFX-METHOD#Lines 1|S-RFX-METHOD · R5-METHOD-01 v1.0 · L1–L127 · R5 release, frozen method and simulation controls]]

## Check the result

Apply the frozen approach consistently. Treat a material change by the authorized process and retain the deciding evidence and release history.

## Related work

- [[10_Knowledge/Specify complete goods and the acceptance test|Specify complete goods and the acceptance test]]
- [[10_Knowledge/Write a service scope that can be accepted|Write a service scope that can be accepted]]
- [[10_Knowledge/Score, moderate, and document supplier evaluation|Score, moderate, and document supplier evaluation]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Choose RFI, RFQ, or RFP for the open decision|Choose RFI, RFQ, or RFP for the open decision]] · [[10_Knowledge/Confirm decision authority for the whole exposure|Confirm decision authority for the whole exposure]]
- **Constrains:** [[10_Knowledge/Score, moderate, and document supplier evaluation|Score, moderate, and document supplier evaluation]] · [[10_Knowledge/Trace requirements through offers, minutes, and contract terms|Trace requirements through offers, minutes, and contract terms]] · [[10_Knowledge/Route a changed seller offer through the proper gate|Route a changed seller offer through the proper gate]]
- **Uses input:** [[20_Playbooks_and_Tools/Decide if an RFx is ready to send|Decide if an RFx is ready to send]] · [[20_Playbooks_and_Tools/Record evaluation evidence and moderation|Record evaluation evidence and moderation]]
- **Produces:** [[10_Knowledge/Control clarifications, submissions, and late changes|Control clarifications, submissions, and late changes]] · [[10_Knowledge/Score, moderate, and document supplier evaluation|Score, moderate, and document supplier evaluation]] · [[10_Knowledge/Trace requirements through offers, minutes, and contract terms|Trace requirements through offers, minutes, and contract terms]]
