---
id: "CASE-VN-DAIRY-01"
type: "case"
domain: "Simulated Vietnam case"
aliases: ["Vietnam dairy case", "Saigon Fresh simulation", "Alpha vs Beta", "P2P O2C micro-case"]
procurement_ids: ["K-TCO", "K-PAYMENT-TIMING", "K-SUPPLY-PLAN", "K-ACCEPT", "K-INVOICE-MISMATCH"]
management_modules: ["M02", "M03", "M04", "M05", "M06"]
kpi_ids: ["K03", "K04", "K05", "K06", "K08a", "K08b", "K08c", "K09"]
source_ids: ["S-PROC-CASH", "S-PROC-TCO", "S-PROC-PLAN", "S-PROC-C17", "S-MGMT-V3-PDF", "S-MGMT-VAL-CSV"]
simulation_status: "SIMULATED"
currency: "VND"
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Vietnam chilled dairy distribution P2P to O2C simulation

> [!caution] SIMULATED Training Case
> All company names, supplier quotes, lot quantities, dates, and `VND` figures in `CASE-VN-DAIRY-01` are **SIMULATED**. They demonstrate the theoretical link between Procurement and Operations Management and do not represent a live commercial transaction.

## Business scenario and baseline scope

**Saigon Fresh Cold Distribution** (simulated B2B food distributor in Ho Chi Minh City) supplies `1L` chilled pasteurized milk cartons to supermarkets. All figures use an ex-VAT `VND` basis across a `35-day` operating window. Check `30_Cases/CASE_VN_DAIRY_01_Dataset.csv` for the full daily ledger.

| Baseline parameter | Value | Source rule |
| --- | --- | --- |
| Contract selling price | `35,000 VND / carton` | Fixed B2B customer contract |
| Daily B2B demand (deterministic) | `100 cartons / day` | Baseline volume assumption |
| Customer payment term (`DSO`) | `25 days` from invoice | Supermarket credit cycle |
| Direct variable handling and delivery | `3,000 VND / sold carton` | Attributable variable cost |
| Fixed cold-room and staff overhead | `4,000,000 VND / month` | Fixed inside normal capacity |
| Supplier lead time (`L`) and review cycle (`R`) | `L = 2 days`, `R = 7 days` | Weekly ordering cadence |
| Usable warehouse commercial shelf life | `10 days` (`1,000 cartons`) | Cold-chain limit (`2°C to 8°C`) |
| Opening unrestricted cash pool | `30,000,000 VND` | Minimum Cash floor = `0 VND` |

## Stage 1: Protection period and shelf-life cap (`M05` & `L14`)

Under periodic review (`R = 7`), planners cover demand across the full protection period before the next order arrives:

$$\text{Protection Period} = L + R = 2 + 7 = 9\text{ days}$$

$$\text{Required Cycle Stock} = 9 \times 100 = 900\text{ cartons}$$

Customer remaining shelf-life rules cap usable sales per batch at `10 days × 100 = 1,000 cartons`. Ordering above `1,000 cartons` creates guaranteed expiration loss under [[10_Knowledge/Size replenishment across protection period and shelf life|Size replenishment across protection period and shelf life]].

## Stage 2: Supplier quote TCO and MOQ trap (`B05` & `M04/M06`)

Procurement receives two supplier offers for Batch 1 (`Day 0` order, `Day 2` arrival, `Day 3` sales start):

| Metric (Batch 1) | Supplier Alpha (`Net 30`) | Supplier Beta (`Net 15`) | Bridge insight |
| --- | --- | --- | --- |
| Headline invoice unit price | `25,000 VND` | `23,500 VND` (`-6.0%`) | Beta looks cheaper on unit price |
| Minimum Order Quantity (`MOQ`) | `600 cartons` | `1,200 cartons` | Beta exceeds the `1,000`-carton cap |
| Ordered batch quantity | `900 cartons` | `1,200 cartons` | Alpha matches `900`-carton cycle need |
| Total batch acquisition cost | `22,500,000 VND` | `28,200,000 VND` | Full cash commitment per batch |
| Sellable units under `FEFO` | `900 cartons` | `1,000 cartons` | Beta hits the `10-day` shelf-life cap |
| Expired scrap units (`Day 13`) | `0 cartons` | `200 cartons` | Unsellable units drop to zero `NRV` |
| Recognised Scrap (`K05`) | `0 VND` | `4,700,000 VND` | `200 × 23,500 VND` expensed immediately |
| **Usable acquisition cost / sold carton** | **`25,000 VND`** | **`28,200 VND`** (`+12.8%`) | **Discount reverses on usable TCO** |
| Batch revenue (`35,000 VND/carton`) | `31,500,000 VND` | `35,000,000 VND` | Beta sells `100` more cartons |
| Variable handling (`3,000 VND/sold`) | `2,700,000 VND` | `3,000,000 VND` | Scales with delivered cartons |
| **Batch Contribution (`K04`)** | **`6,300,000 VND` (`20.00%`)** | **`3,800,000 VND` (`10.86%`)** | **Alpha beats Beta by `2,500,000 VND`** |

> [!warning] Naive Margin Error Check (`VAL02`)
> A buyer who ignores `K05` scrap computes Beta contribution as `1,000 × (35,000 - 23,500 - 3,000) = 8,500,000 VND`. That naive figure overstates batch profit by exactly `4,700,000 VND`.

## Stage 3: Cash conversion cycle and two-batch peak funding (`B07` & `M03/M06`)

Assume average `DIO = 5 days` and customer `DSO = 25 days`. Batch 1 invoices on `Day 5` (customer cash arrives `Day 30`). Batch 2 orders on `Day 7` and arrives on `Day 9`. Fixed overhead (`4,000,000 VND`) pays on `Day 15`.

- **Supplier Alpha (`DPO = 30 days`)**: $\text{CCC} = 5 + 25 - 30 = 0\text{ days}$.
- **Supplier Beta (`DPO = 15 days`)**: $\text{CCC} = 5 + 25 - 15 = +15\text{ days}$.

| Cash event (`Day 0` to `Day 32`) | Alpha cash (`VND`) | Beta cash (`VND`) | Operational driver |
| --- | --- | --- | --- |
| `Day 0`: Opening unrestricted cash | `30,000,000` | `30,000,000` | Dedicated working capital pool |
| `Day 11 / 12`: Batch 1 handling outflow | `27,300,000` | `27,000,000` | `900 × 3,000` vs `1,000 × 3,000` |
| `Day 15`: Fixed cold-room overhead | `23,300,000` | `23,000,000` | Monthly fixed operating outflow |
| `Day 17`: Beta Batch 1 `AP` (`Net 15`) | `23,300,000` | **`-5,200,000`** | Beta breaches `0 VND` floor on `Day 17` |
| `Day 20 / 22`: Batch 2 handling outflow | **`20,600,000`** | `-8,200,000` | Alpha reaches its trough (`+20.6M`) |
| `Day 24`: Beta Batch 2 `AP` (`Net 15`) | `20,600,000` | **`-36,400,000`** | Beta trough before first `AR` inflow |
| `Day 30`: Batch 1 customer `AR` inflow | `52,100,000` | `-1,400,000` | `+31.5M` (Alpha) vs `+35.0M` (Beta) |
| `Day 32`: Alpha Batch 1 `AP` (`Net 30`) | `29,600,000` | `-1,400,000` | Alpha settles `AP` from collected cash |

- **Alpha Peak Funding**: `30,000,000 - 20,600,000 = 9,400,000 VND` (**Funding Gap = `0 VND`**, Gate 3 **PASS**).
- **Beta Peak Funding**: `30,000,000 - (-36,400,000) = 66,400,000 VND` (**Funding Gap = `36,400,000 VND`**, Gate 3 **FAIL**).

## Stage 4: Flexible budget variance bridge (`B04/B08` & `M04`)

Management selects **Supplier Alpha** and locks a monthly static budget of `2,700 cartons` (`3 batches × 900`). Actual monthly sales reach `3,000 cartons`, but spot milk purchase cost rises from `25,000` to `25,600 VND/carton` and fixed overhead rises from `4,000,000` to `4,200,000 VND`.

| Line item (`VND`) | Static Budget (`2,700`) | Flexed Budget (`3,000`) | Actual (`3,000`) | Variance breakdown |
| --- | --- | --- | --- | --- |
| Revenue (`35,000 / carton`) | `94,500,000` | `105,000,000` | `105,000,000` | `0` price variance |
| Purchase cost (`25,000` std vs `25,600` act) | `67,500,000` | `75,000,000` | `76,800,000` | **`-1,800,000` Adverse** (`B04` price drift) |
| Variable handling (`3,000 / carton`) | `8,100,000` | `9,000,000` | `9,000,000` | `0` handling variance |
| Fixed overhead | `4,000,000` | `4,000,000` | `4,200,000` | `-200,000` Adverse fixed variance |
| **Operating Profit (`K09`)** | **`14,900,000`** | **`17,000,000`** | **`15,000,000`** | **`+100,000` Net Total Variance** |

- **Sales Volume Variance**: `17,000,000 - 14,900,000 = +2,100,000 VND` Favorable (`+300 × 7,000`).
- **Procurement Purchase Price Variance**: `3,000 × (25,000 - 25,600) = -1,800,000 VND` Adverse.
- **Fixed Overhead Variance**: `4,000,000 - 4,200,000 = -200,000 VND` Adverse.
- **Exact Bridge**: `14,900,000 + 2,100,000 - 1,800,000 - 200,000 = 15,000,000 VND`. Without the flexed budget, volume growth hides the `1,800,000 VND` purchase cost overrun.

## Stage 5: Cold-chain receiving hold and invoice mismatch (`L08/C17` & `M02/M05`)

On `Day 9`, `PO-VN-002` (`900 cartons × 25,000 = 22,500,000 VND`) arrives at the dock:

1. Quality inspection accepts `860 cartons` at `4°C` into usable `FEFO` stock and quarantines `40 cartons` at `11°C` in `Quality Hold`.
2. Supplier Alpha sends `INV-ALPHA-002` for all `900 cartons` (`22,500,000 VND`).
3. Accounts Payable calculates `K08a = +1,000,000 VND`, `K08b = 1 unmatched line`, and `K08c = 1,000,000 VND` against accepted value (`860 × 25,000 = 21,500,000 VND`).
4. Finance places `INV-ALPHA-002` on `Payment Hold` under [[20_Decision_Models/Resolve a cold-chain delivery mismatch before payment|MOD-COLD-HOLD]] until Supplier Alpha issues a signed `1,000,000 VND` Credit Note.
5. Payable cash outflow for `Day 39` drops from `22,500,000 VND` to `21,500,000 VND` upon closure.
