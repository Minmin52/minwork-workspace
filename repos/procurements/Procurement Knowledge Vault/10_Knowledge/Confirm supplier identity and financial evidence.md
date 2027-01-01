---
id: "K-SUPPLIER-ID"
type: "control"
domain: "Sourcing and evaluation"
module: "R4"
aliases: ["supplier due diligence", "entity", "financial ratios", "ownership", "bank verification"]
source_ids: ["S-B11"]
requires: ["[[10_Knowledge/Build a shortlist and use Kraljic at category level]]", "[[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system]]"]
constrains: ["[[10_Knowledge/Independently verify a supplier or bank detail change]]", "[[10_Knowledge/Verify the contract release state before ordering]]", "[[30_Cases/C18-WBANK verification of a proposed payee change]]"]
uses_input: ["[[20_Playbooks_and_Tools/Decide if an RFx is ready to send]]"]
produces: ["[[10_Knowledge/Complete the sourcing plan before issuing the request]]", "[[10_Knowledge/Independently verify a supplier or bank detail change]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Confirm supplier identity and financial evidence

Identify the legal entity expected to contract and the independently verified payment identity before making either decision. [[40_Sources/S-B11#Lines 19|S-B11 · Explicit edition unstated; catalog and byte pin · L19–L24 · 4. Identity: who would contract, who may receive payment]] · [[40_Sources/S-B11#Lines 25|S-B11 · Explicit edition unstated; catalog and byte pin · L25–L34 · 5. Financial condition in plain language]]

## Work through it

Tie registrations, addresses, offers, financial periods, currency, and evidence owner to that entity. Use financial indicators alongside the source statements and operating exposure. Record unexplained differences and obtain independent corroboration. [[40_Sources/S-B11#Lines 35|S-B11 · Explicit edition unstated; catalog and byte pin · L35–L47 · 6. Workflow and tool route]]

## Check the result

Set a disposition with reason, evidence age, review owner and next check. A viable identity or financial ratio alone leaves the capability and payment-master checks open.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Build a shortlist and use Kraljic at category level|Build a shortlist and use Kraljic at category level]] · [[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system|Read P&L, balance sheet, and cash flow as one linked system]]
- **Constrains:** [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]] · [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]] · [[30_Cases/C18-WBANK verification of a proposed payee change|C18-WBANK verification of a proposed payee change]]
- **Uses input:** [[20_Playbooks_and_Tools/Decide if an RFx is ready to send|Decide if an RFx is ready to send]]
- **Produces:** [[10_Knowledge/Complete the sourcing plan before issuing the request|Complete the sourcing plan before issuing the request]] · [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]]
