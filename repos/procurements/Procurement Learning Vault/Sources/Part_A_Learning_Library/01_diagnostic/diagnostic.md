# Entry diagnostic: 90 minutes before R0
Version 1.0 | October 26, 2026 | **SIMULATED** | Preparation, separate from the 80 core hours

This checks starting habits and identifies preparation needs. It is not G1 and has no professional certification status. Use a calculator, paper or spreadsheet. Keep originals, show your arithmetic and label missing facts. Do not open [[Sources/Part_A_Learning_Library/01_diagnostic/diagnostic_solutions.md|solutions]] or model CSVs until all three tasks are attempted. Stop after each 30-minute block and record unfinished work honestly; do not fabricate a completed result. Reviewing answers and additional preparation take time beyond this timed diagnostic.

## Task 1: compare two quotations - 30 minutes

Situation: a training room needs **30 new USB cables**, all compatible with its confirmed connection standard, at reception by May 10, 2027. You are the procurement assistant. Both offers are fictional, dated May 1 and valid through May 15. Assume equal provisional quality and that the prices below exclude tax. For arithmetic only, assume 10% tax on discounted goods plus delivery and fully recoverable tax. Show net delivered cost for comparison and gross cash for planning; this does not establish actual tax treatment.

| Offer | Quantity/price unit | Discount | Delivery charge | Arrival statement |
|---|---|---|---|---|
| QD-A | USD 18 per sealed pack of 5 cables; whole packs only | None | USD 12 once | May 10 confirmed in offer |
| QD-B | USD 3.40 per cable | 5% on goods only | USD 30 once | "About 10 days"; exact date unconfirmed |

Produce a table showing required quantity, purchase quantity, each conversion, goods before discount, discount, net goods, delivery, net delivered total, assumed tax, gross cash and sources. Show one independent check. Write a short provisional comparison and at least two clarification questions. Constraints: do not invent a delivery promise or approval; retain purchase units. Success: equal quantity basis, correct charge/tax base, visible assumptions and a recommendation qualified by missing facts. Suggested time allocation: inputs, 5 minutes; calculations, 15 minutes; checks, 5 minutes; explanation and questions, 5 minutes.

## Task 2: clean 30 source rows - 30 minutes

Input: [[Sources/Part_A_Learning_Library/06_datasets/diagnostic_transactions_raw.csv|diagnostic_transactions_raw.csv]]. This is independent synthetic history, not the cable quote exercise or the later L04 history. Each row is one source transaction line. Quantity and unit price use the purchase UOM. USD only after supplied currency confirmations. No discount, tax, delivery or FX is included in this dataset. Do not add them. The approved supplier mapping is DS01 CableWorks, DS02 KeyBench, DS03 CleanHours. Item mapping: CABLE EACH, factor 1 each; KEYBOARD PACK5, factor 5 each; LABOR HOUR, factor 1 hour. A BOX has no confirmed factor.

Source cards below are fictional evidence supplied to the learner. All ordinary fields not listed as exceptions are confirmed as shown in the raw file. Distinct transaction IDs represent distinct transactions even when amounts repeat. Read source facts before making corrections:

| Source | Confirmed information |
|---|---|
| DSR03 / DQ03 | Quantity 10 each, not a word-valued number |
| DSR05 / DQ05 | Supplier is DS01; surrounding spaces are export artifacts |
| DSR07 / DQ07 | Unit price USD 4.50; comma is a decimal mark in this source |
| DSR09 / DQ09 | Source quantity 5 each; exported 50 is an error |
| DSR12 / DQ12 | Supplier is DS02; case/spaces are export artifacts |
| DSR15 / DQ15 | "BOX" content has not been confirmed; do not substitute PACK5 |
| DSR20 / DQ20 | Unit price USD 18; currency text was appended to price |
| DSR21 / DQ21 | Date means March 4, 2027, not April 3 |
| DSR24 / DQ24 | Quantity is positive 3 hours; export minus sign is an error, not a credit |
| DSR26 / DQ26 | Currency USD |
| DSR28 / DQ28 | Missing currency confirmed USD |
| DSR30 / DQ30 | Exact resubmission of DQ29/DI29; same liability, not a new transaction |

Keep all 30 row IDs in a working table. Add normalized fields, status INCLUDE/HOLD/EXCLUDE_DUPLICATE and a reason. Record every field correction with old/new/source/reason. Compute base quantity separately by item and net USD for included rows only. Show disposition counts, supplier totals and one hand check. Do not delete a source row, turn a missing fact into zero, remove all repeated amounts, or mix hours and each quantities in one meaningful quantity total. Output a clean table/CSV, change log, qualified total and one follow-up action. Suggested time allocation: read source cards, 5 minutes; normalize and assign dispositions, 15 minutes; summarize and check, 7 minutes; write the memo, 3 minutes.

## Task 3: purchase request and clarification email - 30 minutes

Independent request DI-NEED: Ava needs **24 new training headsets for 24 new seats** by May 11, 2027. There are no usable existing headsets for these seats. Net budget ceiling USD 900; cash and actual tax treatment require Finance confirmation. No quotation or reliable estimated amount is supplied. Ben owns compatibility and acceptance requirements; Dana is buyer. P-01's simulated commitment approval threshold would route a supported amount up to USD 5,000 to Robin, but no approval is supplied and no amount may be guessed merely to obtain it.

Ava's message: "Buy 24 good headsets. I prefer Brand Blue. Please get them quickly." The connection type, supported training application, included accessories, delivery confirmation, test method and warranty response are not supplied. Role: assistant preparing an internal request, with no authority to order.

Prepare a draft PR with request ID, requester, purpose, quantity/UOM, required-use/delivery distinction, provisional scope, budget, estimated-value status, approvals needed, acceptance owner, missing facts and next action. Write an email of roughly 120-180 words that prioritizes questions and requests the responsible owners' confirmation. State that clarification does not place an order. Constraints: no invented quote, technical threshold, signature, approval, price or legal conclusion. Success: the need is understandable, unknowns remain visible and the next authorized step is practical. Suggested time allocation: identify gaps, 5 minutes; prepare the PR, 12 minutes; write the email, 10 minutes; check, 3 minutes.

Submit all three tasks as v0.1 plus the retained raw file and a note of actual time. Then use the separate solutions for error analysis. A draft PR with honest unknowns is better evidence than a fictional complete approval. The [[Sources/Part_A_Learning_Library/00_course/course_guide.md|course guide]] explains how additional preparation fits outside the scheduled core. This diagnostic's structure comes from the roadmap; all numeric inputs and scoring recommendations are internal design choices.
