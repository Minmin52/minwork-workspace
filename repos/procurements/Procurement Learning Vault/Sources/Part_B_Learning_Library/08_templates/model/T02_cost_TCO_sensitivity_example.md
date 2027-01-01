# T02 — Completed cost and sensitivity example

Version 1.0 | SIMULATED planning model | Separate feedback material

Basis: NG-27, 20 complete computers, three-year common service horizon and base three-year useful life. Buyer supplies displays and deploys the image. Complete units include operating system, keyboard, mouse, necessary adapter and bundled hardware warranty. The USD 14,500 net ceiling covers initial delivered acquisition. Reporting is net USD; tax is assumed fully recoverable at 10% only for teaching gross cash. Base analytical FX is 1.10 USD/EUR dated October 31, 2026. These are anonymous planning alternatives, not R5 supplier bids.

## Price basis

| Option | Complete-unit source price | Delivered acquisition calculation | Net USD |
|---|---|---|---:|
| TCO-A | USD 580 hardware + 30 OS + 10 accessories = 620/EACH | 20 × 620 + 200 delivery | 12,600 |
| TCO-B | USD 640 + 30 + 10 = 680/EACH | 20 × 680 + 250 | 13,850 |
| TCO-C | EUR 450 + 30 + 10 = 490/EACH | (20 × 490 + 500) EUR × 1.10 USD/EUR | 11,330 |

Source OPT-TCO-A/B/C-v1.0 and supplied price CSV. These are offered-price components, not verified production cost or margin. Option C's **acquisition only** is in EUR; all following allowances are already USD. Re-translating them would misstate the comparison.

## Completed base build

| Component, USD over three years | A | B | C | Basis |
|---|---:|---:|---:|---|
| Acquisition | 12,600 | 13,850 | 11,330 | Above |
| Replacement | 0 | 0 | 0 | Base useful life meets horizon |
| Operation | 2,700 | 1,800 | 2,100 | 20 × 3 × annual 45/30/35 |
| Maintenance | 2,100 | 600 | 480 | 20 × 3 × annual 35/10/8; bundled repair excluded |
| Quality allowance | 1,800 | 900 | 720 | 20 × 3 × annual 30/15/12; estimated scenarios, not measured probabilities |
| Internal transition capacity | 600 | 700 | 3,800 | Whole-project hours 12/14/76 × USD 50/hour |
| Disposal | 500 | 500 | 500 | 20 × USD 25 |
| Less terminal receipt | (1,000) | (1,800) | (1,200) | 20 × year-three assumed USD 50/90/60 |
| **Nominal economic TCO** | **19,300** | **16,550** | **17,730** | Sum once |
| Forecast net project cash | 18,700 | 15,850 | 13,930 | Economic TCO less already-funded internal capacity; still includes contingencies/uncertain receipts |
| Initial supplier commitment candidate | 12,600 | 13,850 | 11,330 | Acquisition only; zero separately committed maintenance |

Operation driver check: A uses 225 kWh/computer-year × USD 0.20/kWh = USD 45/computer-year; 20 × 3 × 45 = USD 2,700. B/C use 150/175 kWh and the same teaching tariff. These are fictional power/tariff estimates. Existing identical displays are excluded from differential costs, not asserted to consume no power.

Independent A sum: 12,600 + 2,700 + 2,100 + 1,800 + 600 + 500 − 1,000 = USD 19,300. B is the lowest economic cost under base assumptions. C has the lowest modeled project cash because internal capacity costs differ; this does not make either view universally superior. Use the view that matches the decision and disclose both.

## Checked sensitivities

| Scenario | A economic TCO | B | C | Implication |
|---|---:|---:|---:|---|
| Base: 20, life 3, FX 1.10 | 19,300 | 16,550 | 17,730 | B lowest |
| CH-01 quantity 25, unapproved | 23,925 | 20,450 | 21,075 | B lowest; A/B acquisition exceed current cap. C within acquisition cap does not approve the scope change. |
| Life 2, still three years of service | 26,150 | 23,075 | 24,710 | Replace all units in year 2; two exit events, extra 25% internal transition and stated original/replacement terminal receipts |
| FX 0.95 USD/EUR, 20/life 3 | 19,300 | 16,550 | 16,185 | C becomes lowest: plausible teaching reversal, not a market forecast |
| Optional 40 units, separate hypothetical expansion | 37,800 | 32,150 | 31,110 | C lowest; scope/funding/process review needed |
| Life 4, common horizon still 3 | 18,300 | 15,550 | 16,930 | Different explicit three-year terminal values; no fourth year of service silently added |

Life-two B hand check: initial 13,850 + replacement 13,850 + operation 1,800 + maintenance 600 + quality 900 + capacity 875 + two disposal events 1,000 − original year-two receipt 2,600 − replacement after-one-year receipt 7,200 = **23,075**. Values are stated resale assumptions, not accounting depreciation. At base volume C = USD 6,400 + EUR 10,300 × FX, so at 0.95 its TCO is USD 16,185. The B/C crossover is (16,550 − 6,400)/10,300 = about 0.9854 USD/EUR, conditional on all other assumptions.

## Cash timing example

Assume the valid, undisputed invoice is received January 8, 2027 and acceptance also occurs that day. P-01 default payment is 30 calendar days from invoice receipt, **February 7**, subject to eligibility and approval; acceptance is not a new reset rule. B's default net payment is USD 13,850, gross USD 15,235. Its requested, unapproved 20% advance would be USD 2,770 net / 3,047 gross on the explicitly hypothetical January 6 advance date, before completed acceptance, with USD 11,080 net / 12,188 gross balance February 7. Gross payments sum to USD 15,235. An advance needs its own exception/risk/funding approval; none is authorized here.

C's requested 60-day balance would fall March 9, 2027 under the same invoice-date assumption. It is unapproved. Changing days alone changes liquidity and credit exposure; the nominal acquisition price and economic TCO do not change. A different financing/discounted-value analysis would require additional explicit assumptions.

Decision limit: these checks support a planning comparison and follow-up questions. They establish no award, future payment, baseline approval or realized saving. Sources and formula/workbook bindings are in the [[Sources/Part_B_Learning_Library/08_templates/T02_cost_TCO_sensitivity.md|blank tool]].
