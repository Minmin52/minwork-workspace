---
id: "DM-AR-BASELINE"
type: "playbook"
domain: "Data and receivables"
module: "M02"
evidence_id: "E02"
kpi_ids: ["K01", "K02", "K08a", "K08b", "K08c"]
aliases: ["kế hoạch 30 ngày công nợ", "E02", "AR baseline", "first 30 days"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]", "[[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]"]
constrains: ["[[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots]]", "[[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps]]"]
uses_input: ["[[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps]]"]
produces: ["[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Build a reconciled 30-day AR baseline

Establish a trustworthy, comparable Accounts Receivable baseline in four weekly steps with Finance ownership before scaling automation or collection pressure. [[40_Sources/S-MGMT-V3#First30|S-MGMT-V3 · First 30 Days · L365–L389]]

## Work through it

1. **Week 1 (Scope & Source):** Confirm entity, currency, cutoff date, Finance owner, and raw extracts for invoices, receipts, allocations, and credit adjustments.
2. **Week 2 (Structure & Check):** Validate table grain, unique keys, missing due dates, and duplicate allocation IDs.
3. **Week 3 (Reconcile & Explain):** Run `K08a/b/c` against the AR control ledger, isolate `K02 Unallocated Cash` and unapplied credits, and log customer disputes in the Collection Action Log (`E02`).
4. **Week 4 (Snapshot & Transfer):** Freeze the comparable as-of snapshot, document restatements separately, and hand over refresh rules to a backup owner.

## Check the result

Release the `E02 Reconciled AR Pack` only when population coverage is declared and every unmatched or gross reconciliation exception (`K08b`, `K08c`) has an owner and due date.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]] · [[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots|Model receivables, allocations, and as-of cutoff snapshots]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]]
- **Constrains:** [[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots|Model receivables, allocations, and as-of cutoff snapshots]] · [[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps|M02 AR change, unallocated cash, and net-zero reconciliation traps]]
- **Uses input:** [[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps|M02 AR change, unallocated cash, and net-zero reconciliation traps]]
- **Produces:** [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]]
