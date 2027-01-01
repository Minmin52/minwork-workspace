# Annex service observation data dictionary
Version 1.0 | October 25, 2026 | **SIMULATED future pilot observations for R2 only**

File: [annex_cleaning_observations.csv](annex_cleaning_observations.csv). It is a synthetic 20-visit pilot sample used to test proposed monitoring definitions, not proof of actual performance or an acceptance record for the R1 existing site. This deliberate change of site and evidence stage is explicit. No payments are authorized by these data.

Each row is one scheduled visit at NS-27. `record_id` is stable; `simulation` labels invented records; `site_id` identifies the new annex. The four visit/inspection fields contain 1 for yes, 0 for no. `ordinary_rework_required` flags an ordinary failed checklist. `rework_due_met` is 1/0 only where rework is required; blank means not applicable, not zero or missing. `evidence_id` points to a fictional signed checklist observation represented by the row's note; no actual image or real personal data exists. `note` supplies the observed reason.

Counts: 20 scheduled, 20 completed, 20 inspected, 17 first-inspection passes, 3 ordinary reworks, 2 reworks by due time. First-inspection pass rate = 17/20 = 85%. Visit completion = 20/20 = 100%. Timely ordinary rework = 2/3 = 66.67%. These are original calculated results, not external benchmarks. Keep first-inspection failure even after rework; do not relabel it as a first-time pass.

Proposed simulated pilot targets: 100% visit completion, at least 95% first-inspection pass rate, and 100% timely ordinary rework. These targets require service-owner, safety, commercial and supplier validation before being agreed. A good average cannot waive a mandatory safety requirement. Zero scheduled visits gives not applicable for completion rate; zero inspected visits gives not assessed for first-inspection pass rate; zero reworks gives not applicable for timely-rework rate. A missing expected observation is an evidence gap to investigate, not a pass.

Exception card for L15: NS-OBS-07's inspection sheet later cannot be located. Preserve the original extract and label the new evidence status. Report 16 verified passes/19 verified inspections = 84.21% only as an observed subset, alongside coverage 19/20 = 95% and one unresolved inspection. Do not present that subset as complete period acceptance or quietly keep 85% without a qualification.
