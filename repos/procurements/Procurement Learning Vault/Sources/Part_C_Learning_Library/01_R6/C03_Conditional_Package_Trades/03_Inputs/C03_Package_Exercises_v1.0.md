# C03-INPUT-01 — Guided and independent package exercises

Version 1.0 | SIMULATED, lesson-only proposal cards | No actual supplier response, accepted package or later-round model

Keep [[Sources/01_Shared/Case_Master/C00_Practice_Baseline_v1.0.md|C00 original practice]], [[Sources/01_Shared/Case_Master/C01_Simulated_Process_and_Mandate_v1.0.md|C01 mandate]] and [[Sources/01_Shared/Case_Master/C02_BATNA_Reconfirmations_v1.0.md|C02 alternatives]], all v1.0, unchanged. These exercises test reasoning in separate classroom scenarios. After C03, reset to the canonical old offers before C04. No supplier private limit is provided.

## Guided card C03-GUIDED-G01

A classroom goods proposal applies a 1% discount to the **whole** original EUR 10,750 complete delivered amount, preserving the required twenty kits, scope/date and warranty/support/data controls. It also asks for sixty-day payment instead of the authorized default thirty days; no Finance approval or financing rate is supplied. It is a proposed departure, not accepted terms.

Calculate the price-only native net, USD net acquisition, economic TCO, modeled net project cash TCO and gross acquisition cash at the fixed teaching rate/tax basis. Separately assess whether the entire proposal is within the supplied mandate. No calculation here approves the payment departure. Keep all original nonprice cost assumptions unchanged for the price-only calculation.

## Guided card C03-GUIDED-S01

A classroom service proposal offers twelve monthly outcome charges of USD 1,140 plus USD 250 mobilization, with all 250 ordinary visits and the original resources/rework, acceptance, induction/access and default payment terms stated unchanged. Compare the complete annual amount and the separate first-month net allocation with the original. Do not deduct the lower mobilization fee twice or treat the fee as an advance. Other current evidence/release conditions remain open.

## Independent cards: raw file and definitions

Use [[Sources/Part_C_Learning_Library/01_R6/C03_Conditional_Package_Trades/03_Inputs/C03_Proposal_Cards_v1.0.csv|C03_Proposal_Cards_v1.0.csv]]. These are new classroom proposal facts, not answer keys. Blank fields mean “not applicable,” not zero cost unless the inclusion statement supports it.

- `proposal_id`, `case_id`, `supplier_id`, `scope_state` identify the scenario; “lesson only” does not replace the canonical offer version.
- Goods `quoted_complete_net_EUR` includes delivery and the stated kit scope. Do not add the old EUR 450 freight to an expressly complete delivered amount.
- Services `monthly_outcome_net_USD` and `mobilization_net_USD` must be reconciled across `months` and `ordinary_visits`; no annual answer is supplied in the raw CSV.
- `warranty`, `complete_delivery`, `ordinary_rework`, `payment` and `scope_note` are quoted proposal terms for the learner to inspect. They are not resolved compliance statuses.
- The original Cobalt economic reference is USD 16,085 and its acquisition is USD 11,825 at fixed 1.10 USD/EUR; all other model assumptions stay unchanged **only where** the proposal is actually equivalent. Meadow's original annual reference is USD 14,100 for 250 visits.

For each proposal, compute only what its evidence supports. Distinguish a comparable price-only bridge from a noncomparable headline calculation. Record missing/changed obligations and a controlled next action; do not invent a replacement warranty price, extra visits or approved alternative timing.
