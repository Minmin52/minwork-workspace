# T01 - Quote normalization and data-quality check

Version 1.0 | October 25, 2026 | **SIMULATED completed examples** | [[Sources/Part_A_Learning_Library/07_templates/template_library.md|Index]]

Use the common document-control header from the index. Preserve the original quote and raw data separately. This Markdown table holds inputs and written formulas; it is not a working spreadsheet. A CSV can hold data, not functioning PivotTables or formatting.

## Blank quote comparison

| Quote/source/date | Required each | Each per quote unit | Quote units to buy | Currency | Price per quote unit | Goods discount | One-time delivery | USD per currency unit, rate date | Net USD | Assumed tax and gross USD | Suitability / missing information |
|---|---:|---:|---:|---|---:|---:|---:|---|---:|---|---|
| — | — | — | — | — | — | — | — | — | — | — | — |
| — | — | — | — | — | — | — | — | — | — | — | — |
| — | — | — | — | — | — | — | — | — | — | — | — |

**Complete each field:** Quote/source/date points to the original offer and version. Required each is the actual need. Each per quote unit is the confirmed pack conversion. Quote units to buy is required each divided by pack size, rounded up only where whole packs are required; disclose excess units. Currency and price retain the quote's basis. Discount states percent and what it applies to. Delivery records whether the charge is per order, pack or visit. FX states direction and date, not just a bare rate. Net USD applies discount, adds charges, then converts. Tax and gross show the exercise assumption and cash requirement separately. Suitability lists mandatory gaps and clarification owners; a cheap unresolved offer is not an approved selection.

Copy these calculation checks:

| Check | Learner entry |
|---|---|
| Need and pack calculation with units | — |
| Net formula and substitution | — |
| Tax basis/rate/recoverability assumption | — |
| Independent hand calculation | — |
| Base ranking and decision limits | — |
| Changed assumption, revised result and interpretation | — |

The first field shows dimensional consistency; formula records the arithmetic; tax distinguishes fact from assumption; hand check uses an independent calculation; ranking is provisional until scope and mandatory needs are resolved; sensitivity changes one stated input while preserving the original.

## Completed comparison: 20 computers

Source: [[Sources/Part_A_Learning_Library/05_shared/quote_correspondence.md|quote correspondence]], November 2, 2026. Rates and prices are invented teaching inputs. All offers are provisionally equivalent technically, pending clarification. Tax assumption: 10% on discounted goods plus delivery, fully recoverable; net delivered cost is the comparison basis.

| Quote | Required each | Each/quote unit | Quote units | Currency | Price/unit | Discount | Delivery | FX | Net USD | Tax USD | Gross USD | Status |
|---|---:|---:|---:|---|---:|---:|---:|---|---:|---:|---:|---|
| Q-A | 20 | 1 | 20 | USD | 720 | 5% goods only | 220 USD | 1 USD/USD | 13,900 | 1,390 | 15,290 | Date November 16; tax to verify |
| Q-B | 20 | 5 | 4 | EUR | 3,150 | 0% | 100 EUR | 1.10 USD/EUR, November 2 | 13,970 | 1,397 | 15,367 | Date November 16; tax/FX to verify |
| Q-C | 20 | 1 | 20 | USD | 665 | 0% | 900 USD | 1 USD/USD | 14,200 | 1,420 | 15,620 | Arrival and warranty unresolved |

Visible checks: Q-A = `20 each x 720 USD/each x (1 - 0.05) + 220 USD = 13,900 USD`. Q-B = `(4 packs x 3,150 EUR/pack + 100 EUR) x 1.10 USD/EUR = 13,970 USD`. Q-C = `20 x 665 + 900 = 14,200 USD`. Pack check: `4 packs x 5 each/pack = 20 each`. Q-A's USD 720 list price is higher than Q-C's USD 665, but the discount and delivery make its net delivered total lower. No award is authorized.

Sensitivity: at the alternative `1.08 USD/EUR`, Q-B = `12,700 x 1.08 = 13,716 USD`, below Q-A by USD 184. The apparent ranking reverses because FX changes. Gross cash becomes USD 15,087.60. Check: 1.08 is lower than 1.10, so the same EUR amount should cost fewer USD. This does not predict a real exchange rate.

Q-C-v2 delivery at USD 300 produces `13,300 + 300 = 13,600 USD`; its unconfirmed three-week arrival does not meet a mandatory November 16 date. Retain Q-C and label the revised offer; do not erase the qualification.

## Blank data-quality log

| Raw row/record ID | Field and original value | Issue / evidence | Proposed clean value | Action and owner | Status | Effect on totals/decision |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

**Instructions:** Identify an exact raw row; preserve its old value; state why it is questionable; enter a replacement only with evidence; distinguish corrected, excluded duplicate, retained valid, and unresolved; name the person who must confirm; calculate the effect so a material correction is visible. Never delete raw rows to improve a total.

**Completed miniature example, supplemental simulated record DQ-EX01:** Row `E01` contains supplier ` Cedar Devices `, quantity `2`, UOM `pack`, pack size `5`, price `700 USD/each`. Trim surrounding spaces in a separate standardized supplier-name field. Do not change quantity to `2 each`; normalized quantity is `2 packs x 5 each/pack = 10 each`, so goods amount is USD 7,000. The source basis is preserved. A calculation of USD 1,400 would understate by USD 5,600. The reviewer checks the original unit-price basis before accepting the correction.

Blank reconciliation:

| Measure | Learner entry |
|---|---|
| Raw count / retained / excluded / unresolved counts | — |
| Raw reported total and its meaning | — |
| Correction bridge by issue and currency | — |
| Clean total by currency, then FX basis if relevant | — |
| Duplicate candidate review and source evidence | — |
| Reviewer/date and remaining questions | — |

Record counts must reconcile. A correction bridge explains each monetary change; totals in different currencies must not be added before a stated conversion. Keep unresolved records visible instead of treating blanks as zeros. This is a simulated control design informed by GAO's completeness, accuracy and validity concepts ([2025 Green Book, section 10.18](https://www.gao.gov/assets/gao-25-107721.pdf)).

**Completed reconciliation for supplemental DQ-EX01 only:** one raw row; one retained; zero excluded; zero unresolved after source-unit verification. If the imported reported amount was USD 1,400 from the wrong unit basis, the correction bridge is `1,400 + 5,600 = USD 7,000`. Quantity remains 2 packs in source fields and 10 each in normalized fields. No duplicate candidate exists in this one-row miniature; reviewer checks pack/price basis and records the actual review date. This miniature does not replace the separate 30-row task or claim its totals.
