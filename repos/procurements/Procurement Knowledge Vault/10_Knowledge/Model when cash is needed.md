---
id: "K-PAYMENT-TIMING"
type: "method"
domain: "Commercial analysis"
module: "R3"
aliases: ["payment terms", "cash profile", "cash requirement", "advance", "tax recovery"]
source_ids: ["S-B07", "S-L03"]
requires: ["[[10_Knowledge/Separate cost, profit, cash, and working capital]]"]
constrains: ["[[10_Knowledge/Evaluate a concession as a whole package]]", "[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]"]
produces: ["[[10_Knowledge/Connect procurement commitments to cash and service]]", "[[10_Knowledge/Evaluate a concession as a whole package]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Model when cash is needed

Build dated cash events from the actual contractual triggers and the confirmed approval and funding assumptions. [[40_Sources/S-B07#Lines 21|S-B07 · 1.0 · L21–L36 · 5. Explanation]] · [[40_Sources/S-B07#Lines 37|S-B07 · 1.0 · L37–L49 · 6. Workflow and workbook route]]

## Work through it

Separate an advance, delivery invoice, accepted service period, tax cash and confirmed recovery, modeled internal capacity, and financial commitments. Include currency and confirmed cash dates. Compare peak cumulative exposure using the same decision scope. [[40_Sources/S-B07#Lines 50|S-B07 · 1.0 · L50–L57 · 7. Worked A profile — 30 analysis minutes]] · [[40_Sources/S-L03#Lines 40|S-L03 · 1.0 · L40–L61 · Cash flow: put events on dates]]

## Check the result

Flag timing assumptions that need Finance or authority review. Keep the economic total, temporary cash peak, and eligibility/approval of each payment separately visible.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Separate cost, profit, cash, and working capital|Separate cost, profit, cash, and working capital]]
- **Constrains:** [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]] · [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Uses input:** [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]]
- **Produces:** [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]] · [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]]
