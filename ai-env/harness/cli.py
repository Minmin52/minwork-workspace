"""CLI entry point for Home-Repo AI Harness checks, math verification, library rebuild, and doctor."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

from .contracts import default_ai_env_root, default_workspace_root, discover_targets
from .math_checks import verify_cross_repo_reconciliation, verify_finance_math, verify_markets_math, verify_sales_math
from .telemetry import record_event
from .validators import validate_target

REQUIRED_TOOLS = [
    r"D:\Antigravity\tools\bin\markitdown.exe",
    r"D:\Antigravity\tools\bin\markitdown-mcp.exe",
    r"D:\Antigravity\tools\bin\graphify.exe",
    r"D:\Antigravity\tools\bin\skillspector.exe",
    r"D:\Antigravity\tools\uv-tools\graphifyy\Scripts\python.exe",
    r"D:\Antigravity\tools\node\knap.cmd",
    r"D:\Antigravity\tools\node\defuddle.cmd",
]


def _select(targets, repo_arg: str):
    if not repo_arg or repo_arg.lower() == "all":
        return targets
    wanted = {x.strip().lower() for x in repo_arg.split(",")}
    return [t for t in targets if t.name.lower() in wanted or t.root.name.lower() in wanted]


def cmd_check(args, ai_env: Path, ws: Path) -> int:
    t0 = time.monotonic()
    targets = _select(discover_targets(ai_env, ws), args.repo)
    if not targets:
        print(json.dumps({"error": f"No matching harness target for '{args.repo}'"}))
        return 2
    results = []
    all_issues = []
    for t in targets:
        issues = validate_target(t, ai_env)
        results.append({"repo": t.name, "profile": t.profile, "ok": len(issues) == 0, "issue_count": len(issues), "issues": issues})
        all_issues.extend(issues)
    dur_ms = round((time.monotonic() - t0) * 1000)
    payload = {"command": "check", "duration_ms": dur_ms, "repos_checked": len(targets), "passed": sum(1 for r in results if r["ok"]), "total_issues": len(all_issues), "results": results}
    if not args.no_telemetry:
        record_event({"command": "check", "repo": args.repo, "repos_checked": len(targets), "total_issues": len(all_issues), "duration_ms": dur_ms})
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        for r in results:
            tag = "[PASS]" if r["ok"] else f"[FAIL:{r['issue_count']}]"
            print(f"{tag} {r['repo']} ({r['profile']})")
            for iss in r["issues"]:
                print(f"  - {iss['code']} | {iss['file']}: {iss['why']} -> Fix: {iss['fix_command_or_edit']}")
        print(f"Summary: {payload['passed']}/{payload['repos_checked']} passed, {payload['total_issues']} issue(s) ({dur_ms}ms)")
    return 0 if not all_issues else 1


def cmd_verify_math(args, ai_env: Path, ws: Path) -> int:
    t0 = time.monotonic()
    repos_dir = ws / "repos"
    issues = []
    checked = []
    if args.repo in ("all", "markets") and (repos_dir / "markets").is_dir():
        checked.append("markets")
        issues.extend(verify_markets_math(repos_dir / "markets"))
    if args.repo in ("all", "sales") and (repos_dir / "sales").is_dir():
        checked.append("sales")
        issues.extend(verify_sales_math(repos_dir / "sales"))
    if args.repo in ("all", "finance") and (repos_dir / "finance").is_dir():
        checked.append("finance")
        issues.extend(verify_finance_math(repos_dir / "finance"))
    if args.repo == "all":
        checked.append("cross-repo-reconciliation")
        issues.extend(verify_cross_repo_reconciliation(repos_dir))
    dur_ms = round((time.monotonic() - t0) * 1000)
    payload = {"command": "verify-math", "duration_ms": dur_ms, "checked": checked, "total_issues": len(issues), "issues": issues}
    if not args.no_telemetry:
        record_event({"command": "verify-math", "repo": args.repo, "total_issues": len(issues), "duration_ms": dur_ms})
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        status = "[PASS]" if not issues else f"[FAIL:{len(issues)}]"
        print(f"{status} Math verification ({', '.join(checked)}) in {dur_ms}ms")
        for iss in issues:
            print(f"  - {iss['code']} | {iss['repo']} | {iss['file']}: {iss['why']}")
    return 0 if not issues else 1


def cmd_rebuild_library(args, ai_env: Path, ws: Path) -> int:
    script = ws / "repos/business-library/scripts/build_library.py"
    if not script.is_file():
        print(json.dumps({"error": f"Missing {script}"}))
        return 2
    res = subprocess.run([sys.executable, "-B", str(script)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout.strip())
    if res.returncode != 0:
        print(res.stderr.strip(), file=sys.stderr)
    return res.returncode


def cmd_doctor(args, ai_env: Path, ws: Path) -> int:
    tool_checks = [{"path": t, "exists": Path(t).is_file()} for t in REQUIRED_TOOLS]
    missing_tools = [x["path"] for x in tool_checks if not x["exists"]]
    targets = discover_targets(ai_env, ws)
    contract_results = []
    all_issues = []
    for t in targets:
        iss = validate_target(t, ai_env)
        contract_results.append({"repo": t.name, "profile": t.profile, "ok": len(iss) == 0, "issue_count": len(iss), "issues": iss})
        all_issues.extend(iss)
    math_issues = verify_markets_math(ws / "repos/markets") + verify_sales_math(ws / "repos/sales") + verify_finance_math(ws / "repos/finance") + verify_cross_repo_reconciliation(ws / "repos")
    payload = {
        "command": "doctor",
        "missing_tools": missing_tools,
        "enrolled_targets": len(targets),
        "contract_passed": sum(1 for r in contract_results if r["ok"]),
        "contract_issues": len(all_issues),
        "math_issues": len(math_issues),
        "ok": not missing_tools and not all_issues and not math_issues,
        "results": contract_results,
        "math_details": math_issues,
    }
    if not args.no_telemetry:
        record_event({"command": "doctor", "ok": payload["ok"], "missing_tools": len(missing_tools), "contract_issues": len(all_issues), "math_issues": len(math_issues)})
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print("=== AI-ENV Harness Doctor ===")
        print(f"Tools: {len(tool_checks) - len(missing_tools)}/{len(tool_checks)} present")
        for mt in missing_tools:
            print(f"  [MISSING] {mt}")
        print(f"Contracts: {payload['contract_passed']}/{payload['enrolled_targets']} passed ({payload['contract_issues']} issues)")
        for r in contract_results:
            tag = "[PASS]" if r["ok"] else f"[FAIL:{r['issue_count']}]"
            print(f"  {tag} {r['repo']} ({r['profile']})")
        print(f"Math Reconciliation: {'[PASS]' if not math_issues else f'[FAIL:{len(math_issues)}]'}")
        print(f"Overall: {'OK' if payload['ok'] else 'FAILED'}")
    return 0 if payload["ok"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Home-Repo AI Harness CLI")
    parser.add_argument("--workspace-root", type=Path, default=None)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--no-telemetry", action="store_true")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_check = sub.add_parser("check")
    p_check.add_argument("--repo", default="all")

    p_math = sub.add_parser("verify-math")
    p_math.add_argument("--repo", default="all")

    sub.add_parser("rebuild-library")
    sub.add_parser("doctor")

    args = parser.parse_args()
    ws = (args.workspace_root or default_workspace_root()).resolve()
    ai_env = ws / "ai-env" if (ws / "ai-env").is_dir() else default_ai_env_root()
    handlers = {
        "check": cmd_check,
        "verify-math": cmd_verify_math,
        "rebuild-library": cmd_rebuild_library,
        "doctor": cmd_doctor,
    }
    return handlers[args.cmd](args, ai_env, ws)


if __name__ == "__main__":
    raise SystemExit(main())
