# L01 - Units, packs, ratios, and percentages

Version 1.0 | R0: Data and business foundations | Prerequisite: complete the separate entry diagnostic | Core time: 300 minutes.

All names, prices and records in these activities are **SIMULATED**. This lesson builds calculation habits for quotation review and purchase requests; it does not authorize a purchase. Keep [[Sources/Part_A_Learning_Library/02_R0/L01_solutions.md|solutions]] closed until feedback. Start with the [[Sources/Part_A_Learning_Library/05_shared/case_brief.md|case brief]] and [[Sources/Part_A_Learning_Library/05_shared/quote_correspondence.md|quote correspondence]].

## Learning objectives and time

By the end, you should be able to convert a quoted pack quantity to a needed each quantity, calculate a discount and a percentage change with the correct base, state a service quantity with its period, and stop a calculation when the unit is unconfirmed. These support accurate request quantities, comparable quotations and explanations to a reviewer.

| Activity | Minutes | What to do |
|---|---:|---|
| Read and explain | 60 | Read the teaching text; reproduce each example in your own notes |
| Analyze | 60 | Retrieval 15; opening example 20; reason through units and bases 25 |
| Produce and practice | 120 | Guided practice 45; independent practice 55; exception 20 |
| Feedback | 30 | Mark your work against the separate solutions and explain errors |
| Revise and explain | 30 | Save corrected work and give the oral explanation |
| Total | **300** | Five learning hours |

## Retrieve before reading further - 15 minutes

Without checking your diagnostic, write what a quote must say before you can calculate total quantity. Calculate 10% of 200 and explain the word "of." Write one reason a displayed price of 50 might be more expensive than a price of 12. Then compare your notes with this lesson: a price requires a currency, a unit and a defined quantity. An incorrect unit can change an order by a factor of five even when multiplication is correct.

## Opening problem - 20 minutes

Ava needs 20 computers. Beacon's quote says EUR 3,150 per pack of five, quantity four packs. A colleague copies "4" into a request field labeled "computers." Four is the correct number of packs, but the wrong number of computers. Another colleague enters 20 packs, which would buy 100 computers. Both mistakes originate in a lost unit rather than difficult arithmetic.

The improved request says: "20 computers, purchased as 4 packs x 5 computers per pack; quoted price EUR 3,150 per pack; no substitution of pack content without review." It preserves the need, purchase unit and conversion. A consistent unit basis makes price comparison meaningful; NIST's retail unit-pricing guidance illustrates this principle, although its legal labeling rules are not Northstar procurement rules. [R0S01: NIST, Unit Pricing Guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/1181e2025/NIST.SP.1181e2025.html)

## Understand the quantities

The **unit of measure (UOM)** tells you what one quantity means: each computer, pack, hour, visit or month. A **pack size** tells you the number of base units inside a purchase unit. An each quantity and a pack quantity describe the same goods only after conversion. "Unit" without a definition is insufficient.

Use dimensional reasoning: write the units next to the numbers and cancel the matching units. Beacon's quantity is `4 packs x 5 computers/pack = 20 computers`. The pack units cancel. The quote's implied goods price per computer is `EUR 3,150/pack ÷ 5 computers/pack = EUR 630/computer`. This is a useful intermediate figure; it excludes delivery and conversion to USD and cannot yet establish the cheapest delivered offer.

Reverse the conversion when planning orders: required purchase units equal required each units divided by each per purchase unit. If only whole packs may be ordered, round the purchase quantity **up**, not to the nearest whole number. For 23 keyboards in packs of five, `23 each ÷ 5 each/pack = 4.6 packs`, so order five packs and receive 25 keyboards. Surplus is `25 - 23 = 2 keyboards`. A five-pack purchase at USD 50 per pack costs USD 250 before any additional charges. Check: four packs give only 20 keyboards and cannot meet the stated 23-keyboard need. Do not automatically decide the surplus is acceptable: the requester confirms need and storage, and the approver confirms spend.

Services require equally clear units. Twelve **months** describes a period of coverage; it is not twelve visits. A proposed 250 annual visits at two hours per visit describes `250 visits x 2 hours/visit = 500 visit-hours`. If the staffing number is unknown, that does not tell you the labor-hours: two people working two hours each produce four labor-hours. A monthly fixed fee also need not be an hourly contract. Keep commercial billing units separate from operational measurements. The new-annex service's 250 visits are the simulated approved NS-CAL-01 count: 261 weekdays less 11 approved closure dates. The original provisional calendar estimate is retained in the shared case as a superseded assumption.

## Ratios, percentages and denominators

A **ratio** compares quantities. Eighteen accepted computers to 20 delivered computers is `18:20`, which simplifies to `9:10`. The accepted fraction is `18/20 = 0.90`; multiplying by 100 gives 90%. Always name the denominator: 90% of delivered computers were accepted. It is not 90% of ordered computers unless the quantities happen to be equal.

A percentage means "per hundred." Five percent of USD 14,400 is `5/100 x USD 14,400 = USD 720`. For Q-A, goods before discount are `20 computers x USD 720/computer = USD 14,400`. The five-percent goods discount is USD 720. Net goods are `14,400 - 720 = USD 13,680`, equivalently `14,400 x (1 - 0.05)`. One USD 220 delivery charge then gives USD 13,900 net delivered. Check: ten percent of 14,400 is 1,440, so five percent should be half that amount. A goods-only discount must not be applied to delivery unless the quote explicitly includes it.

**Percentage points** subtract percentages. Moving acceptance from 90% to 95% is five percentage points. The **relative percentage increase** uses the original rate: `(95 - 90)/90 x 100 = 5.56%`, rounded to two decimals. The same underlying change has two valid descriptions with different units; state which one you mean. Do not report it as a five-percent relative improvement.

For ordinary percentage change in a price or quantity use `(new - old)/old x 100`. A required quantity moving from 20 to 23 computers rises by `3/20 x 100 = 15%`. A reduction from 23 back to 20 is `-3/23 x 100 = -13.04%`; the base has changed. A zero original value makes this percentage-change formula undefined, so explain the absolute change instead.

## Repeatable workflow - 25-minute reasoning block

| Step and role | Input and action | Output and check |
|---|---|---|
| 1. Procurement assistant | Read request and original quote; capture quantity, UOM, pack definition, currency and scope verbatim | Source-labeled input table; do not silently overwrite quoted units |
| 2. Requester | Confirm actual required each quantity or service coverage | A need quantity distinct from the supplier's order unit |
| 3. Assistant | Convert using a written factor; round only if whole purchase units are required | Ordered quantity and surplus; multiply back to confirm supply meets need |
| 4. Assistant | Identify percentage base and charge scope; show formula and substitution | Calculation with units; separate goods, discount and charges |
| 5. Reviewer | Check one calculation independently; ask what an unclear "unit" means | Checked result or documented hold with named clarification owner |
| 6. Assistant | Save source, assumptions, result, author and version | Traceable comparison input; authority remains with the approver |

Spreadsheet users can enter quantity and price in separate cells, then use `=B2*C2`. Excel formulas begin with an equals sign; cell references let you change inputs without retyping the arithmetic. A spreadsheet is optional: the written calculation must be understandable on paper. [R0S06: Microsoft, Overview of formulas in Excel](https://support.microsoft.com/en-us/excel/get-started/overview-of-formulas-in-excel)

## Guided practice - 45 minutes

Situation: you are Northstar's procurement assistant reviewing Q-A and Q-B. Inputs: the linked quote correspondence and [[Sources/Part_A_Learning_Library/06_datasets/practice_quotes.csv|practice_quotes.csv]]. Constraint: calculate in each quote's currency; FX comparison belongs to L02. Output: `L01_unit_review_v0.1.md` with source IDs, formulas, units and one question.

1. With full support, fill: `4 ____ x 5 computers/____ = ____ computers`; then calculate Beacon's implied goods price per computer.
2. With reduced support, calculate Q-A list goods, goods discount, discounted goods and delivered net amount. Write why the delivery charge receives no discount.
3. Without a formula prompt, calculate how many whole packs of five are required for 23 computers, the resulting surplus and Beacon's goods total at the unchanged pack price. Do not invent a discount or assume deadline suitability.
4. Write a two-sentence message to Ava explaining the difference between required quantity and purchase quantity. Ask for approval of any surplus rather than quietly changing the need.

Success: units cancel correctly, all steps can be repeated, and the message does not promise an order.

## Independent workplace practice - 55 minutes

Situation: Dana asks for a compact check sheet. Role: assistant; no approval authority. Inputs: these simulated cards, case brief and the reusable [[Sources/Part_A_Learning_Library/07_templates/template_library.md|template library]]. Constraints: no price or quantity may be guessed; round money to cents and percentages to two decimals after calculating.

- Card A: 23 keyboards needed; five each per pack; USD 50 per pack; whole packs only; no tax or delivery in this card. State pack quantity, received each quantity, surplus and goods total.
- Card B: a fixed cleaning fee is USD 1,200 for one month. The planning calendar has 20 visits, two clock-hours per visit and one worker. Calculate planned visits, labor-hours and the analytical cost per visit and per labor-hour. State why these ratios do not change the monthly contract's billing unit.
- Card C: 18 of 20 scheduled visits meet the checklist; next month 19 of 20 meet it. Calculate both rates, percentage-point change and relative rate change. Identify the evidence needed before claiming performance improved.
- Card D: a fee increases from USD 1,200 to USD 1,260. Calculate absolute and percentage increase, using the original monthly fee as the base.

Submit the four calculations and a 120-word explanation of what must be confirmed before purchase or payment. A reviewer should find the inputs, units, formula, substituted numbers, result, interpretation and check without asking you to explain missing steps.

## Exception - 20 minutes

The salesperson revises the quote to "23 units at EUR 630 per unit" but does not define "unit" or confirm that packs can be broken. Prepare a decision-log entry with issue, potential impact, source, owner, requested evidence and next action. Calculate the possible each-versus-pack quantities, but label them alternatives. Write a clarification email asking for pack definition, order increment and confirmed total price. Keep the transaction on hold for quantity-dependent approval until clarified. An attractive price does not resolve an undefined order unit.

## Common mistakes and repair

| Mistake | Why it happens | Detect and correct |
|---|---|---|
| Entering 20 packs for 20 computers | Need and quote units copied into one field | Multiply back; show required each and purchase packs separately |
| Calculating 5% as 5 x the amount | Percent sign treated as a whole-number multiplier | Replace 5% with 0.05 and compare with a 10% mental check |
| Discounting the delivery charge | One total used for all components | Read discount scope and calculate goods first |
| Comparing monthly and hourly prices | A familiar number hides different scope | Define period, visit count, staffing and billing basis |
| Reporting five points as five percent | Denominator omitted | Label each rate, subtract for points, divide by original for relative change |

## Submission, feedback and revision

Submit the guided check sheet, four independent cards, exception log/email and a revision note. Score out of 20 internal practice points: pack/UOM accuracy 6; percentages and charge bases 6; traceability and hand checks 4; clarification and authority judgment 4. Earn each point for correct, visible evidence rather than an unsupported final number. Target 16/20 with all unit errors corrected; this is an instructional target, not G1 or a professional certification standard.

During feedback, open the solutions, mark errors by cause (input, unit, base, formula, rounding or judgment) and explain one correction. During revision, retain v0.1 and save v0.2 with old/new result and source. Give a two-minute explanation: "How do I know four packs supply 20 computers, and what changes if demand becomes 23?" A written transcript is acceptable. Check your explanation for a stated unit, visible conversion, surplus decision and authority limit.

## Recap and glossary

Never multiply an unlabeled quantity by an unlabeled price. Convert to a shared basis, preserve purchase increments, identify the percentage base and use a second check. Unknown commercial facts require clarification.

**UOM:** unit of measure. **Base unit:** the common quantity used for comparison. **Pack size:** base units in one purchase unit. **Ratio:** one quantity compared with another. **Percentage:** fraction expressed per hundred. **Percentage point:** difference between two percentages. **Surplus:** received quantity above the confirmed need. **Assumption:** an explicitly labeled input that has not been verified as fact.

Next: [[Sources/Part_A_Learning_Library/02_R0/L02_lesson.md|L02]] adds FX, delivery, tax assumptions and changing supplier rankings. References used in this lesson: R0S01 and R0S06 linked beside the explanations; full dates and limitations are in the [[Sources/Part_A_Learning_Library/09_quality/research_r0.md|R0 source register]].
