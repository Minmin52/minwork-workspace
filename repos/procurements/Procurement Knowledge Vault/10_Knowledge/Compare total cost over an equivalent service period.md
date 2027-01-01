---
id: "K-TCO"
type: "method"
domain: "Commercial analysis"
module: "R3"
aliases: ["TCO", "whole-life cost", "economic cost", "study period", "recoverable tax"]
source_ids: ["S-B05", "S-B06"]
requires: ["[[10_Knowledge/Normalize supplier offers before comparing price]]"]
constrains: ["[[10_Knowledge/Evaluate a concession as a whole package]]", "[[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run the R3 TCO learner workbook]]", "[[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR]]"]
produces: ["[[10_Knowledge/Find why an exchange rate reverses a TCO ranking]]", "[[10_Knowledge/Score, moderate, and document supplier evaluation]]", "[[10_Knowledge/Explain a price with a cost-driver bridge]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Compare total cost over an equivalent service period

Use a common service and analysis horizon. For the B05 anonymous planning case the comparison is 20 complete computers delivering three years of service. [[40_Sources/S-B05#Lines 21|S-B05 · 1.0 · L21–L38 · 5. Explanation: compare the same service, not just the invoice]] · [[40_Sources/S-B05#Lines 39|S-B05 · 1.0 · L39–L51 · 6. Workflow and editable route]]

## Work through it

Keep acquisition, operating costs, maintenance, quality allowances, transition capacity, disposal and terminal receipts on the same basis. Convert only the EUR acquisition line of the EUR option to USD. Show economic TCO, project cash and supplier commitment separately. [[40_Sources/S-B05#Lines 52|S-B05 · 1.0 · L52–L70 · 7. Worked option A — 30 analysis minutes]] · [[40_Sources/S-B06#Lines 27|S-B06 · 1.0 · L27–L34 · 5. Explanation]]

## Check the result

Check a sample against input units and sums. Option A's guided example gives USD 19,300 economic TCO, USD 18,700 project cash estimate and USD 12,600 initial acquisition. Compare the net acquisition ceiling separately from lifecycle value and funding.

## Related work

- [[10_Knowledge/Normalize supplier offers before comparing price|Normalize supplier offers before comparing price]]
- [[10_Knowledge/Find why an exchange rate reverses a TCO ranking|Find why an exchange rate reverses a TCO ranking]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Normalize supplier offers before comparing price|Normalize supplier offers before comparing price]]
- **Constrains:** [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]] · [[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR|B06 FX ranking reversal at 0.95 USD per EUR]]
- **Uses input:** [[20_Playbooks_and_Tools/Run the R3 TCO learner workbook|Run the R3 TCO learner workbook]] · [[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR|B06 FX ranking reversal at 0.95 USD per EUR]]
- **Produces:** [[10_Knowledge/Find why an exchange rate reverses a TCO ranking|Find why an exchange rate reverses a TCO ranking]] · [[10_Knowledge/Score, moderate, and document supplier evaluation|Score, moderate, and document supplier evaluation]] · [[10_Knowledge/Explain a price with a cost-driver bridge|Explain a price with a cost-driver bridge]]
