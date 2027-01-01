---
id: "K-AUTHORITY"
type: "control"
domain: "Purchasing controls"
module: "R1"
aliases: ["approval limits", "delegation", "RACI", "segregation of duties", "signing authority"]
source_ids: ["S-L06", "S-C01", "S-MANDATE"]
requires: ["[[10_Knowledge/Map procurement from need through closeout]]"]
constrains: ["[[10_Knowledge/Freeze a traceable RFx and evaluation method]]", "[[10_Knowledge/Verify the contract release state before ordering]]", "[[10_Knowledge/Establish what a negotiator may propose]]", "[[10_Knowledge/Route a changed seller offer through the proper gate]]", "[[10_Knowledge/Assess an urgent change before updating commitments]]"]
uses_input: ["[[20_Playbooks_and_Tools/Decide if an RFx is ready to send]]", "[[20_Playbooks_and_Tools/Decide whether a revised offer can proceed]]"]
produces: ["[[10_Knowledge/Establish what a negotiator may propose]]", "[[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Confirm decision authority for the whole exposure

Confirm the authorized actor, action, total exposure, and applicable conditions before any commitment. Role involvement and approval authority answer different questions. [[40_Sources/S-L06#Lines 30|S-L06 · 1.0 · L30–L37 · Use RACI to explain participation]] · [[40_Sources/S-L06#Lines 38|S-L06 · 1.0 · L38–L47 · Apply authority to the right value]]

## Work through it

Identify who prepares, checks, approves, commits, accepts, and pays. Read the controlling approval basis and version. Include linked amounts across the full obligation and flag split requests that would bypass the decision threshold. Keep an interim hold while an authority or conflict issue is open. [[40_Sources/S-L06#Lines 48|S-L06 · 1.0 · L48–L62 · Separate related decisions and control types]] · [[40_Sources/S-C01#Lines 37|S-C01 · 1.0 · L37–L48 · 5. A mandate is narrower than a budget or a recommendation]] · [[40_Sources/S-MANDATE#Lines 7|S-MANDATE · C-PROC-DEC-01 / negotiation mandates v1.0 · L7–L18 · 1. C-PROC-DEC-01: permission for a separate phase]]

## Check the result

Retain the authorized decision record for the exact package, effective period, and scope. Separately verify funding, signing, acceptance, and payment when those gates apply.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Map procurement from need through closeout|Map procurement from need through closeout]]
- **Constrains:** [[10_Knowledge/Freeze a traceable RFx and evaluation method|Freeze a traceable RFx and evaluation method]] · [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]] · [[10_Knowledge/Establish what a negotiator may propose|Establish what a negotiator may propose]] · [[10_Knowledge/Route a changed seller offer through the proper gate|Route a changed seller offer through the proper gate]] · [[10_Knowledge/Assess an urgent change before updating commitments|Assess an urgent change before updating commitments]]
- **Uses input:** [[20_Playbooks_and_Tools/Decide if an RFx is ready to send|Decide if an RFx is ready to send]] · [[20_Playbooks_and_Tools/Decide whether a revised offer can proceed|Decide whether a revised offer can proceed]]
- **Produces:** [[10_Knowledge/Establish what a negotiator may propose|Establish what a negotiator may propose]] · [[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix|Delegate outcomes with decision rights, checkpoints, and skills matrix]]
