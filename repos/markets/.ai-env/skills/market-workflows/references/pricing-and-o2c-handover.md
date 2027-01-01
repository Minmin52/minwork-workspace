# Pricing, Channels, and `procurements` `O2C` Handover

## Vault Lookup Order

1. Query `Market Knowledge Vault/00_Indexes/lookup.py search "<question>"` to find curated `KM-*`, `PM-*`, or `CM-*` records.
2. Read the matched note with `lookup.py open <ID>` and verify source pointers (`P-MKT-*` or `S-MKT-*`).
3. Traverse multi-hop dependencies with `lookup.py relate <ORIGIN_ID> <TARGET_ID>`.

## Mandatory Commercial Math Rules

- **Pocket Price Waterfall (`MK-K05`, `MK-K07`):** Always deduct on-invoice discounts, off-invoice rebates, credit-day financing (`DSO / 365 * Annual_Rate`), variable `COGS` or service payroll, and channel `Cost-to-Serve` before ranking channels (`MK-VAL05`, `MK-VAL06`).
- **Discount Hurdle (`MK-K06`):** Reject any buyer rebate request where required volume lift `(-Price_Cut) / (Old_Pocket_CM + Price_Cut)` exceeds verified demand lift, oligopoly retaliation limits (`MK-K02`), or `M05` capacity (`MK-VAL07`).
- **B2B Upfront Cash (`MK-K09`):** Verify cumulative cash flow across every pre-billing month on service contracts (`MK-VAL09`). Require upfront mobilization deposits or monthly progress billing when peak deficit exceeds the `M03` cash buffer.

## Handshake with `D:\Workspace\repos\procurements`

- `M02` (`AR` Cutoff): Net invoice price, `DSO` terms, and rebate accrual rules.
- `M03` (`13-Week Cash`): Channel collection schedules and B2B mobilization deficits.
- `M04` (`Unit Economics & Budget`): Pocket contribution baselines and channel cost-to-serve drivers.
- `M05` (`Inventory & OTIF`): Bottoms-up `SOM` run-rates, `On-Time Shipment` floors (`MK-K10`), and order accuracy (`MK-K11`).
- `M06` (`Assortment SP01-SP06`): Pilot stop rules and intermediary margin thresholds (`MK-K08`).
