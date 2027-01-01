# Check Rules v1 — Disposable test results

8 December 2026 (ICT) · Windows PowerShell and Python 3.14.10

## Reproduce the run

```powershell
python -X utf8 .\verify_check_rules.py --show-evidence
```

The command exited with code 0. All six cases matched their expected outcomes. Each negative case triggered its specific check while the other three checks still passed. The script ran each case in a fresh temporary folder.

## Observed results

| Case | Expected | Observed evidence |
| --- | --- | --- |
| Valid example | Accept | Seven files and five physical sample pages matched the register. The heading resolved. Two distinct works gave `boxes`. The student Q1 and matching teacher key both carried one point. |
| Broken heading | Reject the heading | `HEADING_NOT_FOUND`. The file still opened, but the changed target `Singular item` was absent and `Plural item` was present. |
| Omitted page | Reject coverage | `PAGE_INVENTORY_MISMATCH`. Reference A had pages 1 and 2. The register in this case contained only page 1. |
| Duplicate authority | Reject source independence | `INDEPENDENT_AUTHORITY_MISSING`. The original and its mirror both used work ID `F-A`. The count dropped from two independent works to one. |
| Contradictory citation | Reject the claim | `CLAIM_CONTRADICTED`. The cited line in Reference B gave `boxs` for the same noun while the claim and Reference A gave `boxes`. |
| False assessment label | Reject the assessed relationship | `NO_SCORED_TARGET`. The prompt continued to elicit `boxes`, and the matched prompt and key recorded zero points. |

## Evidence reviewed

I compared the reported source lines and the example record. Both positive reference passages support the exact word pair. The duplicate points to the same fictional work and the contradictory passage changes the answer for the same singular noun. In the assessment cases, the lesson and target stay consistent while the credited score changes from one to zero.

The fixtures represent a paged source with form-feed characters and use a small set of deliberately simple sentences. The run verifies the behavior of the approval examples. Live PDF and scan review, real course and vault verdicts, live Obsidian navigation and independent review are pending the appropriate approval.

[Check Rules v1](Check%20Rules%20v1.md) · [Example Evidence](Example%20Evidence.json) · [Checker](verify_check_rules.py)
