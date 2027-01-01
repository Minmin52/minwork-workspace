"""Regression tests for Home-Repo AI Harness contracts, math reconciliation, DENIED_PATH, and MCP handlers."""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from harness.contracts import TargetContract, discover_targets, validate_contract_schema
from harness.math_checks import verify_cross_repo_reconciliation, verify_finance_math, verify_markets_math, verify_sales_math
from harness.mcp_server import list_domains, open_evidence, search_federated, trace_path, validate_repo
from harness.validators import validate_target


def test_contract_schema_remediation():
    with tempfile.TemporaryDirectory() as tmp:
        c = TargetContract(name="bad", root=Path(tmp), contract_path=Path(tmp) / "harness.json", data={"schema_version": 2, "profile": "invalid"})
        issues = validate_contract_schema(c)
        codes = {i["code"] for i in issues}
        assert "CONTRACT_MISSING_KEY" in codes
        assert "CONTRACT_SCHEMA_VERSION" in codes
        assert "CONTRACT_INVALID_PROFILE" in codes
        for iss in issues:
            assert all(k in iss for k in ("code", "repo", "file", "violated_invariant", "why", "fix_command_or_edit"))


def test_all_enrolled_targets_discovered():
    targets = discover_targets()
    names = {t.name for t in targets}
    expected = {"ai-env", "coach-studio", "markets", "sales", "procurements", "finance", "business-library", "general-english"}
    missing = expected - names
    assert not missing, f"Missing enrolled harness targets: {missing}"


def test_math_reconciliation():
    repos = ROOT.parent / "repos"
    assert verify_markets_math(repos / "markets") == []
    assert verify_sales_math(repos / "sales") == []
    assert verify_finance_math(repos / "finance") == []
    assert verify_cross_repo_reconciliation(repos) == []


def test_mcp_handlers_and_denied_path():
    doms = list_domains()
    assert doms["count"] >= 8
    hits = search_federated("price waterfall", domains=["markets"], limit=5)
    assert hits["count"] >= 1, f"markets search failed: {hits}"
    sls_hits = search_federated("commission", domains=["sales"], limit=5)
    assert sls_hits["count"] >= 1, f"sales search failed: {sls_hits}"
    fin_hits = search_federated("Account 521", domains=["finance"], limit=5)
    assert fin_hits["count"] >= 1, f"finance search failed: {fin_hits}"
    prc_hits = search_federated("TCO", domains=["procurements"], limit=5)
    assert prc_hits["count"] >= 1, f"procurements search failed: {prc_hits}"
    eng_hits = search_federated("Start Here", domains=["general-english"], limit=3)
    assert eng_hits["count"] >= 1, f"general-english search failed: {eng_hits}"

    for dom, orig, tgt in (
        ("markets", "KM-SOM-ADAMS", "PM-G3-O2C-HANDOVER"),
        ("sales", "KS-TERR-COV", "PS-G3-O2C-FIN-HANDOVER"),
        ("finance", "KF-ACCRUAL-REV", "PF-TAX-EINVOICE"),
    ):
        tr = trace_path(dom, orig, tgt)
        assert tr.get("status") == 0, f"trace_path failed for {dom}: {tr}"

    # DENIED_PATH must block assessor/solution lookups across all domains
    for d in ("markets", "sales", "finance", "procurements", "general-english"):
        denied = open_evidence(d, "assessor_solutions_key")
        assert denied.get("status") == "denied", f"DENIED_PATH failed for {d}: {denied}"

    # Validate read-only domain validation call
    val = validate_repo("business-library")
    assert val["domain"] == "business-library"


def test_general_english_immutability():
    ge = next(t for t in discover_targets() if t.name == "general-english")
    issues = validate_target(ge, ROOT)
    note_issues = [i for i in issues if i["code"] in ("CURRICULUM_NOTE_COUNT", "AUDIT_SCRIPT_FAILED")]
    assert not note_issues, f"general-english audit issue: {note_issues}"


def main():
    test_contract_schema_remediation()
    test_all_enrolled_targets_discovered()
    test_math_reconciliation()
    test_mcp_handlers_and_denied_path()
    test_general_english_immutability()
    print("HARNESS_TESTS_OK 5/5")


if __name__ == "__main__":
    main()
