"""Deterministic per-repo validation math and 4-repo cross-domain reconciliation checks."""
import csv
from pathlib import Path


def _read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _irr(cashflows: list[float], guess: float = 0.15) -> float:
    rate = guess
    for _ in range(100):
        npv = sum(cf / ((1 + rate) ** t) for t, cf in enumerate(cashflows))
        dnpv = sum(-t * cf / ((1 + rate) ** (t + 1)) for t, cf in enumerate(cashflows))
        if abs(dnpv) < 1e-12:
            break
        nxt = rate - npv / dnpv
        if abs(nxt - rate) < 1e-10:
            return nxt
        rate = nxt
    return rate


def verify_markets_math(repo_root: Path) -> list[dict]:
    issues: list[dict] = []
    dairy = {r["channel"]: r for r in _read_csv(repo_root / "Sources/02_Cases/CASE_VN_DAIRY_GTM_01_Dataset.csv")}
    b2b = _read_csv(repo_root / "Sources/02_Cases/CASE_B2B_SVC_GTM_01_Dataset.csv")

    for ch, r in dairy.items():
        list_p = int(r["list_price_vnd"])
        net_inv = int(r["net_invoice_price_vnd"])
        rebate = int(r["off_invoice_rebate_vnd"])
        fin = int(r["payment_term_cost_vnd"])
        pocket = int(r["pocket_price_vnd"])
        cogs = int(r["variable_cogs_vnd"])
        cts = int(r["channel_cost_to_serve_vnd"])
        cm = int(r["pocket_contribution_vnd"])
        if net_inv != round(list_p * (1 - float(r["on_invoice_discount_pct"]))):
            issues.append(_err("markets", "MKT_MATH_NET_INV", ch, "Net invoice price mismatch"))
        if pocket != net_inv - rebate - fin:
            issues.append(_err("markets", "MKT_MATH_POCKET", ch, f"{pocket} != {net_inv - rebate - fin}"))
        if cm != pocket - cogs - cts:
            issues.append(_err("markets", "MKT_MATH_CM", ch, f"{cm} != {pocket - cogs - cts}"))
        cases = round(int(r["reachable_accounts"]) * float(r["expected_win_rate"])) * int(r["annual_cases_per_account"])
        if cases != int(r["annual_som_cases"]):
            issues.append(_err("markets", "MKT_MATH_SOM", ch, f"{cases} != {r['annual_som_cases']}"))

    trough = min(int(r["cumulative_cash_vnd"]) for r in b2b)
    if trough != -280000000:
        issues.append(_err("markets", "MKT_MATH_B2B_TROUGH", "CASE_B2B_SVC_GTM_01", f"Expected -280000000, got {trough}"))

    vals = _read_csv(repo_root / "Sources/00_Curriculum_Blueprint/Validation_Cases_V1.csv")
    if len(vals) != 10:
        issues.append(_err("markets", "MKT_VAL_COUNT", "Validation_Cases_V1.csv", f"Expected 10 cases, got {len(vals)}"))
    return issues


def verify_sales_math(repo_root: Path) -> list[dict]:
    issues: list[dict] = []
    dairy = _read_csv(repo_root / "Sources/02_Cases/CASE_VN_DAIRY_SALES_01_Dataset.csv")
    b2b = _read_csv(repo_root / "Sources/02_Cases/CASE_B2B_SVC_SALES_01_Dataset.csv")

    tot_cases = sum(int(r["annual_som_cases"]) for r in dairy)
    tot_cm = sum(int(r["pocket_contribution_vnd"]) for r in dairy)
    tot_comm_safe = sum(int(r["safe_comm_8pct_pocket_cm_vnd"]) for r in dairy)
    if tot_cases != 49500:
        issues.append(_err("sales", "SLS_MATH_CASES", "CASE_VN_DAIRY_SALES_01", f"Expected 49500, got {tot_cases}"))
    if tot_cm != 3997783200:
        issues.append(_err("sales", "SLS_MATH_CM", "CASE_VN_DAIRY_SALES_01", f"Expected 3997783200, got {tot_cm}"))
    if tot_comm_safe != round(tot_cm * 0.08):
        issues.append(_err("sales", "SLS_MATH_COMM", "CASE_VN_DAIRY_SALES_01", f"{tot_comm_safe} != {round(tot_cm * 0.08)}"))

    mt = next(r for r in dairy if r["channel"] == "MT_Supermarket")
    gt = next(r for r in dairy if r["channel"] == "GT_Traditional")
    if int(mt["naive_comm_3pct_netinv_vnd"]) <= int(gt["naive_comm_3pct_netinv_vnd"]):
        issues.append(_err("sales", "SLS_MATH_TRAP", "MT vs GT", "Naive commission trap invariant violated"))

    base_trough = min(int(r["baseline_cum_cash_vnd"]) for r in b2b)
    dep_trough = min(int(r["deposit_plan_cum_cash_vnd"]) for r in b2b)
    if base_trough != -280000000 or dep_trough != -100000000:
        issues.append(_err("sales", "SLS_MATH_DEPOSIT", "CASE_B2B_SVC_SALES_01", f"Troughs {base_trough}, {dep_trough}"))

    vals = _read_csv(repo_root / "Sources/00_Curriculum_Blueprint/Validation_Cases_V1.csv")
    if len(vals) != 10:
        issues.append(_err("sales", "SLS_VAL_COUNT", "Validation_Cases_V1.csv", f"Expected 10 cases, got {len(vals)}"))
    return issues


def verify_finance_math(repo_root: Path) -> list[dict]:
    issues: list[dict] = []
    dairy = {r["vas_account"]: int(r["amount_vnd"]) for r in _read_csv(repo_root / "Sources/02_Cases/CASE_VN_DAIRY_FIN_01_Dataset.csv")}
    b2b = _read_csv(repo_root / "Sources/02_Cases/CASE_B2B_SVC_FIN_01_Dataset.csv")

    if dairy["511"] + dairy["521"] != dairy["Net 511"]:
        issues.append(_err("finance", "FIN_MATH_NET_REV", "511+521", f"{dairy['511'] + dairy['521']} != {dairy['Net 511']}"))
    expected_ebit = dairy["Net 511"] + dairy["632"] + dairy["641-Var"] + dairy["641-Comm"] + dairy["627-Fix"] + dairy["642-Fix"]
    if expected_ebit != dairy["EBIT"]:
        issues.append(_err("finance", "FIN_MATH_EBIT", "EBIT", f"{expected_ebit} != {dairy['EBIT']}"))
    expected_cit = -round((dairy["EBIT"] + dairy["Tax-Adj"]) * 0.20)
    if expected_cit != dairy["8211"]:
        issues.append(_err("finance", "FIN_MATH_CIT", "8211", f"{expected_cit} != {dairy['8211']}"))
    if dairy["EBIT"] + dairy["8211"] != dairy["421"]:
        issues.append(_err("finance", "FIN_MATH_NI", "421", "EBIT - CIT != Net Income"))

    capex_cf = [-1800000000, 520000000, 560000000, 600000000, 640000000, 680000000]
    npv_val = round(sum(cf / ((1.12) ** t) for t, cf in enumerate(capex_cf)))
    irr_pct = round(_irr(capex_cf) * 100, 2)
    if npv_val <= 0 or irr_pct <= 12.0:
        issues.append(_err("finance", "FIN_MATH_CAPEX", "Cold-Room", f"NPV={npv_val}, IRR={irr_pct}%"))

    m4 = next(r for r in b2b if int(r["month"]) == 4)
    if int(m4["baseline_contract_asset_vnd"]) != 400000000:
        issues.append(_err("finance", "FIN_MATH_CA", "M4", f"Expected 400000000, got {m4['baseline_contract_asset_vnd']}"))

    vals = _read_csv(repo_root / "Sources/00_Curriculum_Blueprint/Validation_Cases_V1.csv")
    if len(vals) != 10:
        issues.append(_err("finance", "FIN_VAL_COUNT", "Validation_Cases_V1.csv", f"Expected 10 cases, got {len(vals)}"))
    return issues


def verify_cross_repo_reconciliation(repos_dir: Path) -> list[dict]:
    """Assert exact mathematical parity across markets -> sales -> finance."""
    issues: list[dict] = []
    mkt_p = repos_dir / "markets/Sources/02_Cases/CASE_VN_DAIRY_GTM_01_Dataset.csv"
    sls_p = repos_dir / "sales/Sources/02_Cases/CASE_VN_DAIRY_SALES_01_Dataset.csv"
    fin_p = repos_dir / "finance/Sources/02_Cases/CASE_VN_DAIRY_FIN_01_Dataset.csv"
    if not (mkt_p.is_file() and sls_p.is_file() and fin_p.is_file()):
        return issues

    mkt = _read_csv(mkt_p)
    sls = _read_csv(sls_p)
    fin = {r["vas_account"]: int(r["amount_vnd"]) for r in _read_csv(fin_p)}

    mkt_cases = sum(int(r["annual_som_cases"]) for r in mkt)
    sls_cases = sum(int(r["annual_som_cases"]) for r in sls)
    mkt_net_inv = sum(int(r["annual_som_cases"]) * int(r["net_invoice_price_vnd"]) for r in mkt)
    mkt_rebate = sum(int(r["annual_som_cases"]) * int(r["off_invoice_rebate_vnd"]) for r in mkt)
    mkt_pocket = sum(int(r["annual_som_pocket_vnd"]) for r in mkt)
    sls_comm = sum(int(r["safe_comm_8pct_pocket_cm_vnd"]) for r in sls)

    checks = [
        ("cases", mkt_cases, sls_cases, "markets vs sales cases"),
        ("net_inv", mkt_net_inv, fin["511"], "markets net invoice vs finance VAS 511"),
        ("rebates", mkt_rebate, -fin["521"], "markets off-invoice rebate vs finance VAS 521"),
        ("pocket_bridge", mkt_pocket, fin["Net 511"] + fin["Memo"], "markets pocket rev vs finance Net 511 + financing bridge"),
        ("comm_bridge", sls_comm, -fin["641-Comm"], "sales 8% commission vs finance 641-Comm"),
    ]
    for code, a, b, desc in checks:
        if a != b:
            issues.append(_err("cross-repo", f"RECON_{code.upper()}", desc, f"{a} != {b}"))
    return issues


def _err(repo: str, code: str, ref: str, why: str) -> dict:
    return {
        "code": code,
        "repo": repo,
        "file": ref,
        "violated_invariant": "Mathematical reconciliation failed",
        "why": why,
        "fix_command_or_edit": "Reconcile upstream/downstream CSV formulas and re-run env-harness.ps1 VerifyMath.",
    }
