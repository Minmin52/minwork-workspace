"""Reusable run_workflow script: fan out a cross-domain SME question across the four business repos."""
DOMAINS = ["markets", "sales", "procurements", "finance"]


def build_prompt(domain: str, question: str) -> str:
    return (
        f"Use the read-only `workspace-harness` MCP (`harness_search` and `harness_open_evidence`) "
        f"scoped to domain `{domain}` to answer: {question}. "
        f"Cite exact source IDs, vault revision, `[SIMULATED]` labels, and cross-repo handshakes."
    )


async def run(ctx, question: str):
    answers = await ctx.parallel([ctx.agent(f"sme-{d}", build_prompt(d, question)) for d in DOMAINS])
    summary = await ctx.agent(
        "sme-synthesizer",
        f"Synthesize these four domain responses into one reconciled executive answer without inventing figures: {answers}",
    )
    return {"question": question, "domains": answers, "synthesis": summary}
