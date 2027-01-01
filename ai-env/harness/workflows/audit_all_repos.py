"""Reusable run_workflow script: audit all enrolled ai-env repositories in parallel."""
# Intended for Antigravity run_workflow tool execution.
REPOS = ["ai-env", "coach-studio", "markets", "sales", "procurements", "finance", "business-library", "general-english"]


def build_prompt(repo: str) -> str:
    return (
        f"Run `pwsh -NoProfile -File D:\\Workspace\\ai-env\\scripts\\env-harness.ps1 Check -Repo {repo} -Json` "
        f"and report whether {repo} passed all contract checks, listing any remediation code and fix."
    )


async def run(ctx):
    results = await ctx.parallel([ctx.agent(f"audit-{r}", build_prompt(r)) for r in REPOS])
    return {"checked": len(REPOS), "reports": results}
