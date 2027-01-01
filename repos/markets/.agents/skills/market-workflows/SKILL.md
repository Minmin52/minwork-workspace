---
name: market-workflows
description: >-
  Domain playbooks for the markets repository. Use for MK01-MK06 lessons,
  G1-G3 commercial gates, SOM and price waterfalls, or procurements M02-M06
  Order-to-Cash handovers.
---

# Market Workflows

Load only the reference file needed for the current task:

- **Curriculum, Teaching, and Gates (`MK01` to `MK06`, `G1` to `G3`):** Read [references/curriculum-and-gates.md](./references/curriculum-and-gates.md) for module sequencing, bottoms-up `SOM` and `ADAMS` rules, B2B `Buying Center` role mapping, learner-first diagnostic sequencing, and `UNASSESSED` gate rules.
- **Pricing, Channels, and `procurements` `O2C` Handover:** Read [references/pricing-and-o2c-handover.md](./references/pricing-and-o2c-handover.md) for `lookup.py` retrieval steps, gross-to-net price waterfalls, discount break-even volume hurdles, B2B upfront service cash gates, and `M02` to `M06` cross-repo handovers.

## Always-Enforced Core Guardrails

- Begin with the target commercial decision, audience, and deliverable.
- Preserve exact module IDs (`MK01` to `MK06`), metric IDs (`MK-K01` to `MK-K12`), source IDs (`P-MKT-01` to `P-MKT-10`), and case IDs.
- Label every synthetic dataset, forecast, or practice figure `[SIMULATED]`.
- Never expose solutions, rubrics, or private negotiation cards before the learner saves an attempt.
- Require explicit user authorization before external pricing publication, customer or competitor contact, contract commitments, or legal claims.
