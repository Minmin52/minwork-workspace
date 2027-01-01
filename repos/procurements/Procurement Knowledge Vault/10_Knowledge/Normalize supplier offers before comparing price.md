---
id: "K-QUOTE"
type: "method"
domain: "Commercial analysis"
module: "R0"
aliases: ["quotation comparison", "commercial normalization", "common basis", "foreign currency"]
source_ids: ["S-L02", "S-B20"]
requires: ["[[10_Knowledge/Put packs and eaches on a common basis]]"]
constrains: ["[[10_Knowledge/Score, moderate, and document supplier evaluation]]", "[[30_Cases/C03 conditional discount with a noncomparable package]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run the R3 TCO learner workbook]]"]
produces: ["[[10_Knowledge/Compare total cost over an equivalent service period]]", "[[10_Knowledge/Score, moderate, and document supplier evaluation]]", "[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Normalize supplier offers before comparing price

Compare offers only after specifying the same requirement, quantity, price basis, site, currency, date, and tax treatment. Record exclusions and departures as decisions that need evidence. [[40_Sources/S-L02#Lines 30|S-L02 · 1.0 · L30–L37 · Build a common basis before calculating]] · [[40_Sources/S-L02#Lines 38|S-L02 · 1.0 · L38–L45 · Currency direction, date and consistency]]

## Work through it

Convert quantities and packages to equivalent units. Rebuild the net delivered amount from line price, freight, one-time fees, qualifying discounts, and required inclusions. Apply the frozen exchange rate in the correct direction and show which amounts are already in reporting currency. Keep recoverable tax and gross cash separate. [[40_Sources/S-L02#Lines 46|S-L02 · 1.0 · L46–L59 · Worked comparison with visible steps]] · [[40_Sources/S-B20#Lines 23|S-B20 · Explicit edition unstated; catalog and byte pin · L23–L36 · 5. Explanation]] · [[40_Sources/S-B20#Lines 37|S-B20 · Explicit edition unstated; catalog and byte pin · L37–L48 · 6. Workflow and spreadsheet checks]]

## Check the result

Cross-check a signed sample against the original offer. Retain the individual source line, version, formula, rounding convention, and missing information. Route a material noncomparable term to the designated review rather than silently pricing an assumed replacement.

> [!warning] B20 workbook route and arithmetic check (2026-12-22)
> For **B20** normalization practice, use the **R5 Goods or R5 Services workbook** and template `T09` ([[20_Playbooks_and_Tools/Record evaluation evidence and moderation|Record evaluation evidence and moderation]]), not the R3 TCO workbook (which models B05/B06 planning options). In `B20_lesson.md` line 53, `1.5 × 200 = 300` calendar hours and `3 × 300 = 900` person-hours (`USD 11,200`) are correct. Dropping the three-person factor reduces hours to **one-third** (`300 / 900`), not one-half. [[40_Sources/S-B20#Verification note (2026-12-22)|S-B20 verification note]]

## Related work

- [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Put packs and eaches on a common basis|Put packs and eaches on a common basis]]
- **Constrains:** [[10_Knowledge/Score, moderate, and document supplier evaluation|Score, moderate, and document supplier evaluation]] · [[30_Cases/C03 conditional discount with a noncomparable package|C03 conditional discount with a noncomparable package]]
- **Uses input:** [[20_Playbooks_and_Tools/Run the R3 TCO learner workbook|Run the R3 TCO learner workbook]]
- **Produces:** [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]] · [[10_Knowledge/Score, moderate, and document supplier evaluation|Score, moderate, and document supplier evaluation]] · [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]]
