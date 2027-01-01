# B06 — Solutions and scenario checks

Version 1.0 | Package verified October 28, 2026 | SIMULATED | Separate model

## Guided checks

FX-095: A USD 19,300; B USD 16,550; C USD 16,185, so C lower than B by 365. At 0.98 C USD 16,494; at 0.99 C USD 16,597. Break-even 0.9854369 USD/EUR. Only EUR acquisition changes. A(q 25)=925×25+800=23,925. No rate probability or approved volume change follows.

## Complete scenario results, USD nominal economic TCO

| Scenario | A | B | C | Lowest modeled |
|---|---:|---:|---:|---|
| BASE:20/life 3/FX1.10 |19,300|16,550|17,730|B|
| VOL-25-CH01 |23,925|20,450|21,075|B|
| LIFE-2 |26,150|23,075|24,710|B|
| LIFE-4 |18,300|15,550|16,930|B|
| FX-095 |19,300|16,550|16,185|C|
| FX-125 |19,300|16,550|19,275|B|
| VOL-40-OPTIONAL |37,800|32,150|31,110|C|

The [[Sources/Part_B_Learning_Library/06_datasets/model/goods_sensitivity_expected_results.csv|full sensitivity CSV]] contains all components/flags; model workbook [[Sources/Part_B_Learning_Library/07_workbooks/R3_TCO_Model.xlsx|R3_TCO_Model.xlsx]], TCO!C17:J24, must agree. Optional 40 remains an unapproved second-room assumption.

## Expanded hand checks and timeline

Life 2 A: initial 12,600 + replacement 12,600 + recurring 6,600 + transition 600×1.25=750 + two exits 20×25×2=1,000 − receipts 20×(70+300)=7,400 =**26,150**. Original batch supplies years 1–2 and exits at year 2 for 70/unit; replacement supplies year 3 and exits after one year for 300/unit. This is still three service-years, not four. B:13,850×2+3,300+875+1,000−20×(130+360)=27,700+3,300+875+1,000−9,800=**23,075**. C:11,330×2+3,300+4,750+1,000−20×(90+260)=22,660+3,300+4,750+1,000−7,000=**24,710**.

Life 4: keep three annual service-years and one exit. A replaces year 3 residual 50 with 100:19,300−20×(100−50)=18,300. B USD 16,550−20×(140−90)=15,550. C USD 17,730−20×(100−60)=16,930. No fourth annual cost is added.

Volume 25 acquisitions: A25×620+200=15,700; B25×680+250=17,250; C(25×490+500)×1.10=14,025. A/B exceed the existing 14,500 acquisition ceiling; C fits that numerical ceiling but all 25-unit scopes remain unapproved. Initial ceiling flags in LIFE-2 describe the initial acquisition only: they do not authorize or fund the future replacement purchase. FX1.25 C acquisition 10,300×1.25=12,875; plus USD 6,400=19,275.

## Volume break-even and interpretation

At life 3/base FX: A=925 q+800; B=[680+3×55+25−90]q+[250+700]=**780 q+950**; C=[490×1.10+3×55+25−60]q+[500×1.10+3,800]=**669 q+4,350**.

Set 780 q+950=669 q+4,350:111 q=3,400; q=**30.6306306**. At 30, B USD 24,350 and C USD 24,420, so B lower 70. At 31, B USD 25,130 and C USD 25,089, so C lower 41. At 40, B USD 32,150 and C USD 31,110, agreeing with the optional grid. This threshold assumes no volume-price/capacity/transition changes and does not approve 31 units. Scope/funding/process review would be required before actual sourcing changes.

Model robustness note: B is the base economic preference and survives the required 25-unit and life changes. C wins in the fictional lower USD/EUR case and above the modeled integer volume threshold under fixed coefficients. Investigate C's transition effort, FX exposure and terminal evidence; validate all options' life assumptions and excluded maintenance/quality ranges. A different recommendation may be defensible if new, legitimate feasibility/risk evidence changes assumptions, but not by choosing inputs solely to favor a supplier.

## Exception combined stress

Blank FX is INPUT REQUIRED, not 0; life 2 needs replacement/service continuity; low/high bounds are not a measured probability distribution. At base 20/life 3/FX1.10, B high costs/low salvage:13,850+60×(40+20+25)+900+20×35−20×60 =13,850+5,100+900+700−1,200=**19,350**. C low costs/high salvage:11,330+60×(23+0+4)+3,000+20×15−20×80=11,330+1,620+3,000+300−1,600=**14,650**. The deliberate asymmetry explores consequence if B performs at pessimistic assumptions while C performs at optimistic ones. It is neither a confidence interval nor a fair replacement base without evidence supporting those differences. Request evidence before relying on it.

## 20-point scoring, feedback and remediation

Boundary 4: one changed input or explicit combined scenario, common horizon, valid FX, unapproved scope. Arithmetic 6: one per required independent scenario plus coherent components and stress. Threshold/check 4: coefficients, equality, neighboring integers, hand-check. Judgment 4: conditional conclusion, material evidence, no probability invention, funding/authority. Communication 2. Partial credit for correct structure with a localized error; ranking-changing errors require correction.

Feedback: “Which assumption could most change the decision, and what evidence would resolve it?” Common errors: two-year horizon instead of life 2, year 3 residual applied to one-year replacement, FX on USD costs, volume approval inferred from a low result.

Fresh remediation: option X=100 q+500; option Y=80 q+1,000. **Check:** equality 20 q=500 →q 25; at 24 X2,900/Y2,920; at 26 X3,100/Y3,080. A crossing says nothing about market probability or approval. Optional further work outside core.

The [[Sources/Part_B_Learning_Library/08_templates/model/T02_cost_TCO_sensitivity_example.md|completed T02 example]] supplies an alternative annotated model format.

## References

See [[Sources/Part_B_Learning_Library/01_R3/B06_lesson.md#14. Verified references|B06 verified references]]: R3-S08 NZ MBIE; R3-S09 NIST common-period and sensitivity methods. Scenario rates/ranges are fictional.
