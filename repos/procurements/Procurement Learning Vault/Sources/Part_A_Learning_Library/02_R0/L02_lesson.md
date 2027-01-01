# L02 - Comparable quotations and changing assumptions

Version 1.0 | R0: Data and business foundations | Prerequisite: L01 | Core time: 300 minutes.

**SIMULATED:** all offers, exchange rates, tax treatment and decision dates are instructional inputs. Compare the [[Sources/Part_A_Learning_Library/06_datasets/practice_quotes.csv|three computer quotations]] together with their [[Sources/Part_A_Learning_Library/05_shared/quote_correspondence.md|correspondence]]; the CSV is not the entire commercial record. Do not open [[Sources/Part_A_Learning_Library/02_R0/L02_solutions.md|solutions]] until feedback. The R0 comparison is analytical practice and does not replace R1's approved framework.

## Objectives, workplace purpose and timing

You will normalize three offers to a common quantity, currency and charge basis; calculate gross cash separately from the selected relevant-cost basis; state missing information; and explain a ranking reversal without treating an unconfirmed assumption as fact. These skills support a reviewable quote-comparison sheet and a conditional recommendation.

| Activity | Minutes | Task |
|---|---:|---|
| Read/explain | 60 | Teaching text and calculations |
| Analyze | 60 | Retrieval 15; opening worked problem 20; comparison reasoning 25 |
| Produce/practice | 120 | Guided comparison 45; independent service exercise 55; change scenario 20 |
| Feedback | 30 | Check arithmetic and reasoning with solutions |
| Revise/explain | 30 | Save a revised comparison and decision explanation |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

Write the number of computers in four packs of five and Q-A's discounted goods amount without looking back. Explain why a five-percent goods discount does not automatically cover delivery. Correct answer anchors are 20 computers and USD 13,680 discounted goods. If either was wrong, recompute using units before proceeding. List one unknown that would matter even if the price were correct.

## Opening problem - 20 minutes

Cove displays USD 665 per computer, below Alder's USD 720 list price. A colleague declares Cove cheapest. Yet Q-A discounts goods and charges USD 220 delivery, while Q-C charges USD 900 delivery. On the same 20-computer basis, Q-A costs USD 13,900 net delivered and Q-C USD 14,200. The cheaper displayed unit price leads to a higher delivered cost. Furthermore, Q-C has not confirmed the required November 16 arrival or its warranty response. A numerical rank is only one part of a usable decision.

Write the weak conclusion: "Choose the USD 665 offer." Improve it: "At the stated inputs, Q-A has the lowest net delivered cost among the three arithmetic totals; Q-C's delivery date and warranty response remain unresolved, and no commitment is authorized." The improved version names the basis, conditions and authority limit.

## Build a common basis before calculating

**Normalization** means restating offers so differences are visible and comparable. It is not changing a supplier's offer to what you wish it had said. Start with one need: 20 provisionally equivalent training computers delivered together. Capture original quote unit, pack content, order quantity, currency, price, discount base, delivery, tax statement, delivery date and validity. Preserve source IDs and distinguish confirmed facts from teaching assumptions. The consistent-unit principle is illustrated by NIST's unit-pricing guidance; this library applies it to an original buyer comparison, not retail labeling compliance. [R0S01: NIST, Unit Pricing Guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/1181e2025/NIST.SP.1181e2025.html)

The common basis here is USD net delivered for 20 computers, assuming all input tax is fully recoverable. That assumption makes tax irrelevant to the selected cost rank **within this exercise**, but gross cash still includes tax. If Finance has not confirmed a real tax treatment, show it as an unresolved question and do not call it established. Some charges may be taxed differently in actual jurisdictions. This course supplies a fictional ten-percent rate on discounted goods plus delivery so arithmetic is reproducible; it does not supply tax advice.

Relevant cost is the cost that belongs in the specified decision. At this stage, include offered goods after eligible discounts plus necessary delivery. Do not invent installation, financing, import, downtime or disposal estimates; ask whether a real comparison needs them. Those matters are outside this simple teaching model unless an activity provides values. A comparison can be arithmetically complete and commercially incomplete.

## Currency direction, date and consistency

An exchange rate describes how much of one currency exchanges for another. Rates change, and an informational reference rate need not be a bank's executable transaction rate. [R0S02: ECB, What is the role of exchange rates?](https://www.ecb.europa.eu/ecb-and-you/explainers/tell-me-more/html/role_of_exchange_rates.en.html)

Our invented base comparison rate is `1 EUR = 1.10 USD`, dated November 2, 2026. Read the unit as USD per EUR. Convert a euro amount by multiplication: `EUR 12,700 x 1.10 USD/EUR = USD 13,970`. The EUR units cancel. The reciprocal is `1/1.10 = 0.9090909 EUR/USD`; using that reciprocal requires division to convert EUR to USD: `12,700 EUR ÷ 0.9090909 EUR/USD ≈ USD 13,970`. Multiplying EUR 12,700 by 0.9090909 produces an incorrectly directed calculation. Check scale: when each euro is worth more than one dollar, the dollar number should exceed the euro number.

Record rate direction, date, source and purpose. The sensitivity rate `1 EUR = 1.08 USD` is an alternative assumption at the **same comparison date**, not a later actual observation or forecast. Do not mix two dates or rates without explaining why. All EUR charges in Q-B use the same stated comparison rate. No bank fee or hedging is included; an actual decision would need Finance's approved approach and relevant fees.

## Worked comparison with visible steps

For each quote, calculate purchase quantity times purchase-unit price. Apply discounts to their stated base, add delivery once, then convert the resulting quoted-currency net amount. Assumed tax equals net USD times 10%; gross cash equals net USD plus assumed tax. Calculate first, then round reported money to cents.

| Quote | Formula and substitution | USD net delivered | Assumed tax | USD gross cash |
|---|---|---:|---:|---:|
| Q-A | `20 each x 720 USD/each x (1-.05) + 220 USD` | 13,900.00 | 1,390.00 | 15,290.00 |
| Q-B | `(4 packs x 3,150 EUR/pack + 100 EUR) x 1.10 USD/EUR` | 13,970.00 | 1,397.00 | 15,367.00 |
| Q-C | `20 each x 665 USD/each + 900 USD` | 14,200.00 | 1,420.00 | 15,620.00 |

Interpretation: Q-A is USD 70 less than Q-B and USD 300 less than Q-C on the base net-delivered basis. Q-C is still unresolved for the firm deadline. Hand check Q-B by separating components: `12,600 EUR x 1.10 = 13,860 USD` goods and `100 EUR x 1.10 = 110 USD` delivery; total USD 13,970. Each quote supplies 20 computers. Net delivered amount divided by 20 gives analytical USD 695.00, USD 698.50 and USD 710.00 per required computer; these are comparison rates, not replacements for the quoted purchase-unit prices.

If all tax is nonrecoverable at the same assumed rate, the relevant amounts become the gross totals and ordering remains A, B, C because every net amount is multiplied by 1.10. That does not establish how any actual tax should be treated. If recoverability differs, obtain Finance's evidence rather than selecting the tax treatment that makes a preferred supplier win.

## Workflow and spreadsheet recipe - 25 minutes

| Role and step | Inputs/actions | Outputs/checks |
|---|---|---|
| Requester + technical lead | Confirm need, quantity, minimum scope and deadline | Common scope; provisional equivalence clearly labeled |
| Assistant | Copy original offers and source IDs into separate input fields | Original quoted units preserved; blanks flagged |
| Assistant | Calculate purchase-unit goods, discount, one-time charges, FX and tax | Calculation sheet with units and visible assumptions |
| Finance/reviewer | Review rate/tax basis and independently recompute one row | Checked arithmetic plus open questions; no false certainty |
| Assistant + Dana | Compare totals and mandatory suitability; draft conditional reasoning | Decision note, missing-information list and authority route |

Optional spreadsheet layout: B purchase quantity; C each per purchase unit; D price; E discount percent as the number 5; F delivery; G USD per currency unit; H assumed tax percent as 10. I `=B2*D2*(1-E2/100)` calculates net goods in quoted currency. J `=(I2+F2)*G2` calculates net USD; K `=J2*(1+H2/100)` calculates gross cash; L `=B2*C2` checks each quantity. Use all formulas consistently and inspect a copied row. Explicit cell inputs make revisions traceable. Excel distinguishes relative and absolute references when copying; later L04 develops the details. [R0S06: Microsoft, Overview of formulas in Excel](https://support.microsoft.com/en-us/excel/get-started/overview-of-formulas-in-excel)

## Guided practice - 45 minutes

Situation: Dana needs a reviewable sheet. Role: assistant. Inputs: Q-A/B/C CSV and correspondence. Output: `L02_comparison_v0.1.md` or a learner-created workbook plus an exported values table. Constraints: all 20 units must be shown; no unconfirmed terms are supplied by guesswork.

1. Reproduce Q-A using the fully worked method. Record four components: list goods, discount, delivery and tax.
2. Calculate Q-B with only these prompts: quoted net EUR; conversion; gross USD; unit check. Compare with Q-A and explain the USD difference.
3. Calculate Q-C without a step prompt; add an information-status column. Include at least four clarification questions across the three offers: tax basis/recoverability, Q-C arrival, warranty response and any actual conversion fee/approved rate.
4. Recalculate Q-B at 1.08 USD/EUR. Preserve the original row and call the new row "sensitivity, same date." Explain who wins arithmetically and why this does not authorize an award.

Success: a reviewer can reconstruct every total from the original quote and see both money and unresolved suitability.

## Independent service comparison - 55 minutes

Situation: for numerical practice only, Cora wants 12 months of cleaning with 250 planned visits. These offers are distinct from FA-S01 and the later NS-27 requirements task. Role: assistant, no supplier selection authority. All three below cover the same provisional ordinary scope and include consumables except where the stated equipment charge is added. Assume ten-percent fully recoverable tax for arithmetic; USD throughout.

| Offer | Stated billing basis | Additional required charge | Information status |
|---|---|---|---|
| SC-A | USD 1,200 per month for 12 months | None | Calendar still to be confirmed |
| SC-B | USD 3,350 per quarter for 4 quarters | USD 600 one-time mobilization | Calendar still to be confirmed |
| SC-C | USD 55 per visit for 250 visits | USD 900 annual equipment provision | Calendar still to be confirmed |

Submit a normalization table with annual net, tax, gross cash, assumed visit count, source card and missing information. Write a 150-word recommendation distinguishing price and fitness. Then change demand to 260 visits. For this activity only, SC-A and SC-B confirm their fixed fees cover 260 visits without change; SC-C retains its stated per-visit fee and equipment charge. Recalculate all three. Draft a short clarification email about final calendar, service acceptance and charge inclusions without revealing another supplier's price. Suggested breakdown: 25 minutes table, 15 changed case, 15 reasoning/email. Success: no multiplication of monthly rates by visits, no hidden equipment charge and no annual total confused with quarterly price.

## Exception/change - 20 minutes

Q-C-v2 reduces delivery from USD 900 to USD 300 if Northstar accepts an unconfirmed three-week arrival. Keep 20 computers at USD 665. Compare its new arithmetic total with base Q-A and sensitivity Q-B. Write a change-log row with old/new delivery, reason, source, total impact and unresolved date. Decide what to clarify, hold or escalate for the November 16 need. A lower arithmetic total cannot compensate for a missed mandatory date. Do not turn an approximate promise into a confirmed arrival.

## Mistakes, feedback and submission

| Mistake | Detection and repair |
|---|---|
| Multiply Q-B's pack price by 20 | The result implies 100 computers; use four packs and show each conversion |
| Convert euro goods but leave delivery in euros | Components use inconsistent currency; convert their sum or each component with matching units |
| Discount all charges | Source says goods only; isolate goods before delivery |
| Rank gross for one offer and net for another | Add common basis and tax-assumption columns; ask Finance about uncertainty |
| Replace base assumptions without a version | Preserve original and compare a labeled sensitivity row |
| Treat a missing date as "probably fine" | Obtain exact confirmation; mark offer unresolved or unsuitable for the stated mandatory date |

Submit guided table, changed-rate comparison, service table and revision, clarification email and Q-C-v2 decision log. Internal practice score 20: computer calculations 8; common basis and assumptions 4; missing-information/clarification quality 4; reasoned conditional decision 4. Target 16/20 and resolve every decision-changing arithmetic/unit error. This is not G1 scoring or an external credential threshold.

Use feedback time to compare with [[Sources/Part_A_Learning_Library/02_R0/L02_solutions.md|solutions]]. Circle an error's root cause and list downstream totals affected. During revision, retain v0.1 and save v0.2. Explain for two minutes: "How can a changed FX assumption reverse a rank, and why could the cheapest revised quote still be unusable?" Self-check for input, date, units, calculated difference, mandatory requirement and authority limit.

## Recap, glossary and connection

Normalization exposes differences; it does not erase uncertainty. A common scope and calculation basis precede ranking. Record FX direction/date, discount base, delivery and tax assumption, and preserve changed-case reasoning.

**Normalization:** restatement on an explicit common basis. **FX:** foreign exchange. **Net delivered cost:** discounted goods plus included delivery before assumed tax here. **Gross cash:** net plus assumed tax payable. **Recoverable tax:** tax assumed recoverable in this model; real treatment requires Finance. **Sensitivity:** recalculation after changing a declared assumption. **Mandatory requirement:** condition that must be met rather than traded away for price. **Conditional recommendation:** reasoning that states unresolved conditions and required approval.

Next: [[Sources/Part_A_Learning_Library/02_R0/L03_lesson.md|L03]] explains why relevant cost, profit and available cash answer different questions. References: R0S01, R0S02 and R0S06 linked beside the explanations; full dates/limits in the [[Sources/Part_A_Learning_Library/09_quality/research_r0.md|R0 source register]]. Reusable comparison and clarification fields are in the [[Sources/Part_A_Learning_Library/07_templates/template_library.md|template library]].
