# Workbook verification

## B06 FX sensitivity

The original R3_TCO_Learner.xlsx is pinned as [[40_Sources/S-WB-TCO]]. Original bytes were read and checked before and after the calculation. The Office companion bytes matched the canonical source: false.

| Scenario | Original workbook inputs | USD per EUR | A USD | B USD | C USD | Lowest |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| BASE | TCO!C18:F18 | 1.10 | 19,300 | 16,550 | 17,730 | B |
| FX-095 | TCO!C23:F23 | 0.95 | 19,300 | 16,550 | 16,185 | C |

Inputs!E7:F22 gives the source drivers. Assumptions!D29 and D34 give the rate. Quantity is 20 complete kits, useful life and service horizon are three years, and amounts are nominal reporting USD. Only C's EUR acquisition is translated. USD 6,400 of net other components remain fixed. Break-even is 0.9854368932 USD per EUR. See [[40_Sources/S-B06#Lines 48|B06 v1.0, guided demonstration, lines 48–55]].

LibreOffice 26.2.4.2 computed eight formulas entered in originally blank TCO!G18:J18 and G23:J23 in a disposable verification copy. The converted XLSX caches for those eight formulas were read back. Existing cached Assumptions!E4 and D28 remained BASE and 1.10 after the test copy was patched. The conclusion uses the explicit scenario rows F18 and F23. A live Microsoft Excel Desktop selector check remains pending.

## P2P and amount checks

Python Decimal calculated C17-W3 net USD 1287.50, tax USD 128.75 and gross USD 1416.25. Python datetime confirmed March 31 from the case's recorded March 1 basis plus 30 calendar days. [[40_Sources/S-C17#Lines 61|C17 v1.0, worked exception W3]]

The R8 learner workbook's approved ranges expose the formulas and saved values for its separate I-branches. The worked C17-W3 source remains the applicable source for the W3 result.

[Calculation and workbook evidence](FX%20and%20P2P%20Verification.json)
