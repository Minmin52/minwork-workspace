# T01 — Completed spend-control example

Version 1.0 | SIMULATED model | Open after an independent attempt

## Completed charter

Document ANALYSIS-NSH-01 v1.0, prepared by Dana for a simulated Finance review. Dataset NS-HIST-20261031-v1.0 is the 100-row historical export for November 2025–October 2026. Grain: exported invoice/credit-note line, including repeated imports. Purpose: identify supplier/category/period/business-unit questions for planning, not prove cash paid or choose a future supplier. Ava and Cora own future goods/services need decisions; Finance reviews monetary evidence.

Native currencies are USD/EUR; reporting USD uses a simulated analytical rate of 1.10 USD/EUR dated October 31, 2026. Net amounts exclude assumed fully recoverable tax. This is not an observed rate or evidence of Finance's historic booking rates. All raw rows remain. Essential unresolved identity is held; confirmed repeated imports are excluded from the principal sum; supported records are included, retaining signed credits. Aliases use the supplied supplier master; categories use NS-CAT-v1.0. Source controls are 64 USD records totaling USD 26,191 and 36 EUR records totaling EUR 12,734.

Known limitations: held invoice/supplier identity, analytical FX convention, historical scope, estimates not current bid evidence, and no payment ledger. Dana maintains lineage; Finance/document custodian owns recovery of missing evidence. Review before any external use and when evidence changes. Analytical inclusion never authorizes payment.

## Representative completed decisions

| Record | Treatment/preparation | Source and monetary effect | Decision implication |
|---|---|---|---|
| SP009 | INCLUDE; circuit works legacy → LEG01 CircuitWorks Legacy; IT hardware; Corporate; 2025-12 | MASTER-LEG01 supports alias; USD 390 unchanged | Supported historical classification, no new supplier identity inferred |
| SP010/SP011 | Both INCLUDE; INV-LEG-MULTI-01 lines 1/2 | DOC-MULTI01-L1/L2; USD 500 + USD 210 = USD 710 | Invoice-number repetition alone cannot establish duplication |
| SP025 | INCLUDE verified credit −USD 120 | DOC-SP025-L1 links INV-LEG-0001; no monetary correction | Reduce signed activity once; no cash refund is proven |
| SP093 | EXCLUDE_DUPLICATE | IMP-SP093 identifies repeated liability SP018; EUR 630 excluded | Preserve raw record; avoid double-counted activity |
| SP096 | INCLUDE; recover BrightMop Legacy through LEG03 | SRC-SP096 and MASTER-LEG03; USD 970 unchanged | A recoverable name gap differs from unresolved identity |
| SP097 | HOLD | SRC-SP097 lacks essential invoice identity; USD 875 disclosed separately | Finance/document owner obtains source invoice; no guessed ID |
| SP098 | HOLD | SRC-SP098 lacks essential supplier identity; EUR 730 separately disclosed | Master/document custodian resolves identity before supplier allocation |
| SP099 | INCLUDE; 2 PACK × 10 = 20 EACH; USD 40/PACK ÷ 10 = USD 4/EACH | Source amount USD 80 retained, monetary change zero | Normalize both quantity and price, not amount alone |
| SP100 | INCLUDE; source unit price USD 180 → USD 150; 3 EACH; raw USD 540 → USD 450 | SRC-SP100 supports one signed adjustment −USD 90 | Do not count the price and amount changes as two reductions |

Representative log owners are Dana as preparer and Finance as monetary reviewer. Status is “prepared model for simulated review”; these examples do not fabricate a real signoff. The [[Sources/Part_B_Learning_Library/06_datasets/model/spend_dispositions_model.csv|full model disposition]] and [[Sources/Part_B_Learning_Library/06_datasets/model/spend_correction_log_model.csv|correction log]] retain every record.

## Completed bridge and checks

| Currency | Raw records/amount | Duplicate exclusion | Hold exclusion | Signed correction | Included records/amount | Independent difference |
|---|---:|---:|---:|---:|---:|---:|
| USD | 64 / 26,191 | 282 | 875 | -90 | 62 / 24,944 | 0 |
| EUR | 36 / 12,734 | 1,395 | 730 | 0 | 33 / 10,609 | 0 |

Counts: 95 INCLUDE + 3 EXCLUDE_DUPLICATE + 2 HOLD = 100. Reporting amount = USD 24,944 + EUR 10,609 × 1.10 USD/EUR = **USD 36,613.90**. Held exposure = USD 875 + EUR 730 × 1.10 = **USD 1,678**, outside the principal denominator. Raw reporting amount USD 40,198.40 less duplicate reporting USD 1,816.50, held USD 1,678 and correction USD 90 returns USD 36,613.90.

Checks: SP004 pack 2 × 10 = 20 EACH and USD 20/10 = USD 2/EACH, extension USD 40 unchanged; SP025 and its original USD 240 give USD 120 net; SP010/SP011 both retained; SP100 adjustment counted once. Supplier, category, period and business-unit summaries must each equal the same USD 36,613.90. Share calculations disclose this denominator and held exposure. Historical concentration prompts investigation; it does not establish market power, performance or future savings.

Methods and workbook bindings are in the [[Sources/Part_B_Learning_Library/08_templates/T01_spend_controls.md|blank tool]]. This completed example is a simulated model, not evidence of a real supplier review, invoice approval or learner pass.
