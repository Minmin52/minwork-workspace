# Independent review of actual diagnostic and G1 files

Version 1.1 | October 26, 2026 | Actual-file content review, independent of the assessment author | No learner attempt reviewed

## Scope and review basis

Read every line of the actual saved diagnostic instructions/solutions, raw/model CSVs and correction log, plus all seven actual files in `08_G1`. This review did not rely on a builder script or production-status claim. No builder was executed and no assessment/diagnostic content was edited by this reviewer. The sole new authored deliverable for this review is this report.

Files read:

- `01_diagnostic/diagnostic.md`, `diagnostic_solutions.md`, `diagnostic_transactions_model.csv` and `diagnostic_change_log_model.csv`.
- `06_datasets/diagnostic_transactions_raw.csv`.
- `08_G1/G1_assessment.md`, `G1_inputs.md`, `G1_solutions.md`, `reassessment.md`, `reassessment_inputs.md`, `reassessment_solutions.md` and `rubric_and_remediation.md`.

Compared instructions with actual source inputs, model outputs, P-01 authority/control boundaries and L16's saved 300-minute allocation. Independently recalculated quantities, packs, discounts, delivery, FX, tax, gross cash, rankings/differences, backward dates, diagnostic row corrections/dispositions/totals, rubric weights/minima and timed task sums using native PowerShell arithmetic/date/CSV operations. Readable English and stable identifiers were inspected directly; a local Markdown-link and unfinished-token scan covered all twelve files. The parent's explicit full PR/AP/FUND/FA ID improvements in both PO models were read and confirmed on the actual saved lines.

## Findings requiring correction

| ID | Exact actual-file location | Finding, evidence and implication | Recommended correction | Status at initial review |
|---|---|---|---|---|
| AR-01 | `01_diagnostic/diagnostic_solutions.md:25`; compare `01_diagnostic/diagnostic.md:19–21` and raw/model DQ15 | The initial explanation said the held record had “no verified amount.” Inputs explicitly define quantity/price in purchase UOM and confirm all ordinary fields. DQ15 is 2 BOX at USD 18/BOX, so its nominal purchase-UOM extension is USD 36; unknown BOX content prevents a verified base quantity and its inclusion is held under the exercise rule. Unknown contents should not be taught as making the arithmetic extension unknowable. The required included subtotal USD 1,249 is still correct. | Distinguish the known nominal USD 36 extension from unresolved BOX contents/base quantity and inclusion eligibility. Retain HOLD, blank included-only measures, the original row and USD 1,249 included subtotal. No dataset/model arithmetic change is necessary. | **Closed after parent correction and direct recheck:** current line 25 explicitly states USD 36 nominal, unresolved contents/base quantity, HOLD/excluded-by-status fields and unchanged USD 1,249 subtotal |
| AR-02 | `08_G1/G1_solutions.md:42` and `reassessment_solutions.md:42`; compare both source packs' Stage 1/2 | Both PO models assert delivery to “satellite reception.” Initial inputs specified a satellite workshop/audio-room location but did not supply reception as the exact receiving point. A model should not turn an unsupplied logistical detail into confirmed source fact. | Use “satellite location; exact delivery point to confirm,” or supply reception explicitly in both corresponding input packs. Preserve date, amount, units, authority and full IDs. | **Closed after parent correction and direct recheck:** both actual input packs now explicitly supply Northstar Satellite reception at line 26; both PO models match and retain full PR/AP/FUND/FA IDs |

These were clarification/source-traceability findings. Both are now corrected and directly rechecked. No unresolved decision-changing numerical, approval, acceptance, rubric or timing error was found.

## Diagnostic numerical and output checks

| Check | Independently reconstructed result | Match to actual materials |
|---|---|---|
| QD-A | 30 EACH ÷ 5 EACH/pack = 6 packs; goods USD 108 + delivery 12 = USD 120 net; tax 12; cash 132 | Matches |
| QD-B | 30 × 3.40 = USD 102 goods; 5% discount 5.10; net goods 96.90 + delivery 30 = USD 126.90; tax 12.69; cash 139.59 | Matches |
| Recommendation and uncertainty | QD-A lower by USD 6.90 net; QD-B's approximate arrival does not prove required May 10 delivery | Correctly qualified; no invented approval |
| Data preservation | Raw and model each retain 30 rows/30 unique row IDs | Matches |
| Exact changed original fields | Ten case-sensitive changes, each matched to one correction-log entry with exact old/new/source | Matches; no unlogged original-field mutation |
| Dispositions | 28 INCLUDE, DQ15 HOLD, DQ30 EXCLUDE_DUPLICATE | Matches |
| DS01 | Ten included cable rows: eight × USD 40 + USD 45 + USD 20 = **USD 385**; **95 EACH** | Matches |
| DS02 | Nine included keyboard rows × 2 PACK5 × USD 18/pack = **USD 324**; **90 EACH** | Matches; DQ15 excluded by status |
| DS03 | Nine included labor rows × 3 HOUR × USD 20/hour = **USD 540**; **27 HOUR** | Matches |
| Included total | 385 + 324 + 540 = **USD 1,249**; no meaningful combined total of unlike base quantities | Matches |
| Included row arithmetic | Every included `net_usd = purchase quantity × purchase unit price`; every base quantity uses confirmed EACH/PACK5/HOUR factor | Zero mismatches |
| Remediation arithmetic | 17 cables, PACK6 → 3 packs/18 supplied/one surplus; 3 × 24 + 6 = USD 78 net, tax 7.80, cash 85.80 | Matches |

Ten original-field corrections verified exactly: DQ03 quantity `ten → 10`; DQ05 supplier old/new strings `[" DS01 ", "DS01"]` with surrounding export spaces removed; DQ07 price `4,50 → 4.50`; DQ09 quantity `50 → 5`; DQ12 supplier old/new strings `[" ds02 ", "DS02"]` with spaces/case normalized; DQ20 price `18 USD → 18`; DQ21 date `03/04/27 → 2027-03-04`; DQ24 quantity `-3 → 3`; DQ26 currency `usd → USD`; DQ28 blank currency `→ USD`. CSV comparison preserved literal spaces/case even where a console table visually compressed them. DQ30 retains its stable row ID and transaction DI29; source DSR30 confirms duplicate liability. Other repeated amounts remain included as distinct transactions.

The DI-PR01 model contains known need/24 EACH/date/net ceiling, no usable supply, purpose, provisional compatibility/accessories, estimated amount unknown, cash/tax open, delivery versus use distinction, Ben's acceptance ownership, conditional authority route and practical next steps. It does not fabricate a quote, signature or approval. The email is **155 words**, within the requested approximate 120–180 range, prioritizes technical/delivery/value/funding questions and explicitly does not order. The three 30-minute blocks total 90; review/preparation is separately described. Optional diagnostic scoring totals 60 and is not a professional gate.

## G1 and equivalent reassessment arithmetic

All table amounts below are USD and independently reconstructed from actual offer units and source rates. Assumed tax is 10% of net discounted goods plus delivery; fully recoverable tax remains outside relevant net comparison and inside gross cash.

| Actual offer | Net calculation | Net | Tax | Gross |
|---|---|---:|---:|---:|
| Q-TX | 12 EACH × 540 × 0.98 + 120 | 6,470.40 | 647.04 | 7,117.44 |
| Q-TY | 3 PACK4 × 2,100 + 100 | 6,400.00 | 640.00 | 7,040.00 |
| Q-TZ, base | (12 × EUR 480 + EUR 100) × 1.10 USD/EUR | 6,446.00 | 644.60 | 7,090.60 |
| Q-TZ, sensitivity | EUR 5,860 × 1.08 USD/EUR | 6,328.80 | 632.88 | 6,961.68 |
| Q-HA | 15 EACH × 400 × 0.95 + 150 | 5,850.00 | 585.00 | 6,435.00 |
| Q-HB | 3 PACK5 × 1,900 + 100 | 5,800.00 | 580.00 | 6,380.00 |
| Q-HC, base | (15 × EUR 350 + EUR 60) × 1.10 USD/EUR | 5,841.00 | 584.10 | 6,425.10 |
| Q-HC, sensitivity | EUR 5,310 × 1.08 USD/EUR | 5,734.80 | 573.48 | 6,308.28 |

- First G1: Y < Z < X at base; Y is USD 46 below Z and USD 70.40 below X. At alternative 1.08 USD/EUR, Z < Y < X; Z is USD 71.20 below Y. Rate date remains May 10, 2027; the sensitivity is explicitly an alternative assumption, not a later observation or an amendment to the framework/order.
- Reassessment: B < C < A at base; B is USD 41 below C and USD 50 below A. At 1.08, C < B < A; C is USD 65.20 below B. Date remains June 10, 2027. Every model net/tax/gross/ranking/difference matches.
- Both framework call-offs are distinct from numerical competition: first is 3 PACK4 = 12 EACH at USD 6,400 net, reassessment 3 PACK5 = 15 EACH at USD 5,800. Both exceed Robin's USD 5,000 limit and sit within Eli's over-5,000-through-20,000 limit. Supplied approvals/funding precede instructed release and fit exact remaining framework ceilings. No quote ranking is treated as authority.
- G1 backward check: May 29, 2027 09:00 delivery − 10 calendar days = May 19 09:00 release; + 2 days = May 31 09:00 testing; + 1 = June 1 09:00 use. May 29 is Saturday; source/model expressly require staffing/capacity validation rather than promising it from arithmetic.
- Reassessment check: June 28 09:00 delivery − 10 days = June 18 09:00 release; + 2 = June 30 09:00 testing; + 1 = July 1 09:00 use. All dates and quote-validity/release sequences agree.
- Receipt G1: physical 12 = accepted 8 + unaccepted 4; T001–T008 and T009–T012 are inclusive distinct ranges of 8/4. Reassessment: physical 15 = accepted 10 + unaccepted 5; H001–H010/H011–H015 contain 10/5. No replacement/final acceptance is supplied or invented. Full billed quantities do not create full acceptance; both models retain HOLD, recovery/escalation ownership and no unsupported due date or partial-payment entitlement.
- Rubric fresh numerical remediation: 18 units ÷ PACK6 = 3 packs; (3 × EUR 240 + EUR 30) × 1.20 = USD 900, versus USD 825 at 1.10. The USD 880 comparable offer beats 900 but loses to 825. Matches.

## Completeness, controls, scoring and sequence

The actual source packs provide fresh goods and brief service needs, quotations, explicit rate/date/tax assumptions, meaningful mandatory/preference boundaries, quantity/pack/lead-time rules, independent framework/approval/funding cards, flawed unapproved PR wording, actual simulated test/receipt extracts, invoice claims and both approval-avoidance/unsupported-acceptance pressures. The two variants use different quantities, prices, dates, pack sizes, requirements, locations, service areas/budgets and accepted/rejected counts while testing equivalent skills. Their source IDs remain intact. They do not reuse MP-16 or the continuing cases' numerical answers.

Models populate goods/service requirements, quote reasoning, seven responsibility activities, corrected PR, prepared PO, actual partial receipt/acceptance, invoice review/finance hold and exception response. Service models preserve six-month/24-visit scope, defined areas/tasks/inputs/exclusions, proposed Saturday inspection/rework clocks and open safety/access/cash/change validation. No automatic credits or future service acceptance are asserted. Open facts remain legitimate holds rather than fabricated completions. The receiving-point source gap is closed through the explicit actual input-card additions.

Rubric sub-item maxima were added independently: technical 6+5+3+6 = **20**; commercial 5+7+4+4 = **20**; data 3+4+4+4 = **15**; risk 4+4+4+3 = **15**; implementability 6+4+5+5 = **20**; communication 2+2+3+3 = **10**; total **100**. Minima **10/10/7.5/7.5/10/5**, 80 overall and no unresolved critical error are consistently preserved. Half-point conventions and calibration examples correctly prevent a total from overriding a weak criterion or a critical error.

All seven required critical-error principles are explicit: fabricated data/evidence/sources, concealed conflicts, decision-changing unit/formula errors, ignored mandatory requirements, unauthorized commitments, confidentiality breaches and unsupported legal conclusions. Observable examples and corrective evidence are supplied. Critical-error handling requires a fresh demonstration; self-scoring is provisional and no actual learner pass, professional competence or certification is claimed.

Each assessment's task minutes sum **5+25+10+25+25+10+10+10 = 120**. Exception/oral take 20 within that time. L16 remains **60+60+120+30+30 = 300**, with G1 initial feedback/revision inside the 80-hour core. Fresh reassessment is explicitly an additional 120 minutes plus preparation outside the initial 80 hours. Diagnostic stays separate at 90 minutes. Oral transcript access and practical self-study without a real supplier/system are preserved.

All twelve actual files opened/read successfully; local Markdown targets resolved. No TODO/TBD/PLACEHOLDER or internal tool citation token was found. Input/model CSVs parse with the expected headers and stable identifiers. Fictional records/data are marked SIMULATED; the rubric names internal learning thresholds. Ordinary prose is intelligible US English. No new PDF was created.

## Limits and final status

This is a full actual-file content/arithmetic/control review, not a timed learner pilot, psychometric validation or independent award of competence. No actual learner work was supplied, so no performance score/pass was determined. External primary-source research was not repeated for this assessment-only review; the existing read-source register and Part A policy/curriculum context supply the research basis. Final library-wide coverage/link/source checks remain the parent's responsibility.

## Targeted correction recheck and reviewed snapshots

Directly read the parent's actual corrections; no builder was rerun. AR-01 is closed by the current diagnostic solution line 25. AR-02 is closed by the newly supplied Northstar Satellite reception in both actual source packs, line 26; both model PO lines 42 retain the correct full identifiers: `PR-T01, AP-T01, FUND-T01, FA-T01` and the corresponding H-family IDs.

At the parent's request, performed a **bounded related clarification check**, not a fresh full R0 audit: read `02_R0/L04_solutions.md:70` and related D28/D29 explanation, raw D28/D29 lines and SR28/SR29 source notes. D28's nominal `2 UNIT × USD 50/UNIT = USD 100` is now distinguished from its unconfirmed base-unit content and excluded normalized subtotal; D29's missing price still makes its extension unknown. HOLD statuses and prior included total are unchanged. The clarification is consistent with the corrected diagnostic treatment.

SHA-256 snapshots of the actual reviewed assessment files after corrections:

| File | SHA-256 |
|---|---|
| `01_diagnostic/diagnostic.md` | `FD222852016B717B4CCF3F24927A5E96D740948992423AF916EF3358EBEBD68A` |
| `01_diagnostic/diagnostic_solutions.md` | `FDA388334FCE2644F8740CA9BE6EF64663C076CAE9FD578C450C52C8FE6EDA66` |
| `01_diagnostic/diagnostic_transactions_model.csv` | `A4AAD869AB7E6A94B91240FDB2B2C11C6C35D775FC78B5C405DEE8D18A7FEDE5` |
| `01_diagnostic/diagnostic_change_log_model.csv` | `FCDE7127A51DE6171C9E11C384EB0F09A0AB63D4CC7AE2FDC46498419862A072` |
| `06_datasets/diagnostic_transactions_raw.csv` | `AE3DA260C6A465D8CB09E17281819AC5BF3930F0DEF69BE50B02E884587999D4` |
| `08_G1/G1_assessment.md` | `F2435E9D4E0C520950F741A336F81FCB7A1F7C87F854FBA6BF23E0D4F3C0051E` |
| `08_G1/G1_inputs.md` | `F9A413E8361D3FCFBEF0FFC5E632051C6CE2E0E825C33EA611247696BD08CCDD` |
| `08_G1/G1_solutions.md` | `5AEE47E3E2FFB6F28CAE25415B261EB7F0C1C31CC3FADEC4C52333ED95DAC381` |
| `08_G1/reassessment.md` | `4CD3C3E971BE43E10E89DAEB630070618D04E32BFB7F384354224CDC07B6698B` |
| `08_G1/reassessment_inputs.md` | `13AE7BFCDA7911D17AA7E16613AB9E1CC5294D7F59A87325033081F388A593B4` |
| `08_G1/reassessment_solutions.md` | `40944B4DA0B22659480F68A77114EC27941154DF66E02DA285B18314A8ADB116` |
| `08_G1/rubric_and_remediation.md` | `A19E8BBB4ECC2EAF3257AABB65B8FCC9787A29182045FF728CC05D63D51550BE` |

Bounded R0 clarification snapshot: `02_R0/L04_solutions.md` SHA-256 `6B8A3BDFCC79458E4908CAB61FCE6E14C0997E383C8586CED738A7F85B57197A`.

**Final result: actual diagnostic, G1 and equivalent reassessment content/arithmetic/control/rubric/timing review passes; AR-01 and AR-02 are closed. No unresolved essential finding remains within this review's scope.**
