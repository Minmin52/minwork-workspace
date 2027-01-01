# B05 — Solutions and checked model

Version 1.0 | Package verified October 28, 2026 | SIMULATED | Separate model

## Guided checks

A economic TCO is USD 19,300. C acquisition=(20×EUR 490+EUR 500)×1.10=EUR 10,300×1.10=USD 11,330. B transition 14 h×USD 50/h=USD 700. Five avoided double counts: hardware repairs already bundled; display purchase already buyer-provided; supplier installation excluded while buyer capacity appears once; residual deducted once; unit-price components are not added again over complete price. Accept other genuine boundary checks.

## Full three-option build

| Component USD | A | B | C |
|---|---:|---:|---:|
| Initial acquisition |12,600|13,850|11,330|
| Operation |2,700|1,800|2,100|
| Maintenance exclusions |2,100|600|480|
| Quality scenario allowance |1,800|900|720|
| Internal transition capacity |600|700|3,800|
| Disposal/data handling |500|500|500|
| Residual receipt |−1,000|−1,800|−1,200|
| Nominal economic TCO |**19,300**|**16,550**|**17,730**|

B expanded check:13,850+20×3×(30+10+15)+700+20×25−20×90=13,850+3,300+700+500−1,800=**16,550**. C:11,330+20×3×(35+8+12)+3,800+500−1,200=11,330+3,300+3,800+500−1,200=**17,730**. Recurring USD inputs are not multiplied by 1.10. Independent reasonableness: B costs USD 1,250 more to acquire than A but has USD 3,300 lower recurring allowances, USD 800 more residual and USD 100 more capacity cost; 19,300+1,250−3,300−800+100=16,550.

C has the lowest acquisition 11,330; B the lowest economic TCO 16,550, USD 1,180 below C and USD 2,750 below A. All initial acquisitions fit 14,500: headroom A USD 1,900; B USD 650; C USD 3,170. These are ceiling differences, not realized savings. Whole-life funding and scope/technical feasibility remain unresolved. Full expected components are in [[Sources/Part_B_Learning_Library/06_datasets/model/goods_tco_expected_results.csv|goods_tco_expected_results.csv]]; executable model is [[Sources/Part_B_Learning_Library/07_workbooks/R3_TCO_Model.xlsx|R3_TCO_Model.xlsx]], Cost Build!C7:F42 and TCO!C7:H10 for BASE.

## Annotated recommendation

“On the common 20-computer, three-year, net USD planning basis, B has the lowest nominal economic TCO at 16,550. C's lower acquisition does not offset its much larger assumed internal transition resource, while A has higher recurring allowances. This supports a planning preference for B, not an award. Its 13,850 initial acquisition is within the 14,500 ceiling, but that ceiling does not authorize three years of resources or payment exceptions. Ben should validate transition hours, compatibility and warranty exclusions; Finance should validate the FX/tax/reporting assumptions and future funding; the need owner should confirm volume and useful life. Operation loads, quality allowance and residual receipts remain estimates with supplied ranges. C remains credible if transition can be reduced with evidence or the acquisition FX changes; A may remain relevant if feasibility or risk evidence changes. The next step is sensitivity and market testing, followed by a sourcing plan and controlled evaluation. No supplier is contacted, no actual purchase occurs and no realized benefit is claimed.”

Essential: correct preference under stated assumptions, alternate rationale, three material validation priorities and authority boundary. Wording and which valid priority is emphasized are optional. Reject selecting solely on acquisition or treating every allowance as committed cash.

## Exception: zero residual

Add back the previously deducted receipts once. A USD 19,300+1,000=**20,300**; B USD 16,550+1,800=**18,350**; C USD 17,730+1,200=**18,930**. B remains lowest, but its margin to C narrows from 1,180 to 580. Disposal/data handling remains 500 each. Evidence could include a relevant dated buyer/trade-in offer, condition assumptions, data-erasure/collection terms and the expected exit market basis; it still would not guarantee a future receipt absent commitment. Depreciation is not a replacement cash receipt.

## Scoring, feedback and remediation

20 points: assumptions 4; arithmetic 6 (two per option with components); independent checks 3; distinctions 4 (capacity/cash, commitment, funding, nominal); recommendation 3 (conditional preference, material evidence, credible alternative). Partial credit for transparent sound formulas with a localized corrected slip; no reliance while decision-changing errors remain.

Feedback: “If a component moves, can you explain exactly which evidence and formula changed?” Common errors include applying FX to C's USD allowances, adding warranty repair twice, multiplying fixed transition by quantity, using 19,300 as supplier commitment and calling ceiling headroom a saving.

Fresh remediation: simulated option acquisition 5,000, annual use 800 for 3 years, one-time capacity 300, exit 100 and residual 400. **Check:**5,000+2,400+300+100−400=**7,400 economic TCO**; forecast net incremental cash 7,100 if capacity creates no new payment. Neither is necessarily an approved supplier commitment. Optional repeats outside core.

The [[Sources/Part_B_Learning_Library/08_templates/model/T02_cost_TCO_sensitivity_example.md|completed T02 example]] supplies an alternative annotated model format.

## References

See [[Sources/Part_B_Learning_Library/01_R3/B05_lesson.md#14. Verified references|B05 verified references]]: R3-S08 NZ MBIE and R3-S09 NIST common-horizon method. Northstar inputs and calculations are simulated; the nominal result is not a NIST present-value calculation.
