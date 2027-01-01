---
id: "K-MOBILIZE"
type: "control"
domain: "Contract and mobilization"
module: "R7"
aliases: ["mobilization", "readiness", "site access", "induction", "transition", "asset custody"]
source_ids: ["S-C12"]
requires: ["[[10_Knowledge/Create an obligation and dependency register]]"]
constrains: ["[[10_Knowledge/Verify the contract release state before ordering]]", "[[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]"]
uses_input: ["[[20_Playbooks_and_Tools/Carry the contract into operating review]]"]
produces: ["[[10_Knowledge/Verify the contract release state before ordering]]", "[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Confirm mobilization and incumbent transition evidence

Verify prerequisites before moving work or granting individual access. A readiness arrangement still needs the actual staff, timing, induction, and evidence required at the site. [[40_Sources/S-C12#Lines 9|S-C12 · 1.0 · L9–L16 · 1. Mobilization is a set of evidenced dependencies]] · [[40_Sources/S-C12#Lines 17|S-C12 · 1.0 · L17–L24 · 2. Arrange readiness and individual permission separately]]

## Work through it

Build a milestone list with incumbent handoff, asset or key reconciliation, data transfer, scheduled site checks and fallback. Assign owners for readiness, access, safety, approved interfaces and continuity. [[40_Sources/S-C12#Lines 25|S-C12 · 1.0 · L25–L32 · 3. Transition means controlled custody and continuity]] · [[40_Sources/S-C12#Lines 33|S-C12 · 1.0 · L33–L38 · 4. Kick-off and communication]] · [[40_Sources/S-C12#Lines 39|S-C12 · 1.0 · L39–L42 · 5. Worked teaching example: planning is not attendance]]

## Check the result

Keep unverified readiness visible and hold the affected release if needed. Record actual custody, deactivation, induction and authorized acceptance separately from proposed plans.

## Related work

- [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]]
- [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Create an obligation and dependency register|Create an obligation and dependency register]]
- **Constrains:** [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]] · [[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills|Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]
- **Uses input:** [[20_Playbooks_and_Tools/Carry the contract into operating review|Carry the contract into operating review]]
- **Produces:** [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]] · [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
