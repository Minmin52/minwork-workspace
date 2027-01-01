# DeerFlow pilot on OaOa

This pilot ran the existing four-domain workflow, `harness/workflows/cross_domain_sme_query.py`, with two Python agent runtimes. Both used local Qwen2.5-1.5B-Instruct Q4_K_M on Windows. The baseline used LangChain. The second path used DeerFlow Harness SDK `2.3.0-dev` at commit `0bed5c23514b`. This pilot covered the SDK and the checked-in workflow logic.

The agents could access the simulated case only through the read-only `workspace-harness` MCP server. The configured `graphifyy` interpreter lacked the `mcp` package on OaOa. The pilot used the existing MCP-capable `markitdown-mcp` interpreter for the same server entry point.

| Measurement | LangChain baseline | DeerFlow SDK |
| --- | ---: | ---: |
| Autonomous run time | 60.83 s | 106.53 s |
| Autonomous run model tokens | 7,667 | 19,396 |
| Case notes opened in the autonomous run | 0 of 4 | 0 of 4 |
| Run time with required evidence retrieval | 49.00 s | 81.29 s |
| Model tokens with required evidence retrieval | 7,376 | 14,321 |
| Case notes opened with required evidence retrieval | 4 of 4 | 4 of 4 |
| Guided synthesis restored in a new process | Disabled for this run | Exact text restored in 1.37 s |

Each runtime ran each configuration once. The interval starts at MCP discovery and ends after synthesis. Model download and startup fall outside that interval. Token counts include model inputs and outputs.

Both autonomous runs found the relevant notes and ended with zero valid evidence opens. Required retrieval resolved all four note IDs and recorded the exact vault revisions. Both summaries still omitted the revenue reconciliation. The baseline omitted the procurement finding. DeerFlow placed procurement figures under sales and omitted the finance finding.

The demonstrated DeerFlow benefit was durable state. In this pilot it used more time and tokens. For future trials, require an evidence open and a vault revision for each domain. Check that the synthesis covers all four domains, separates the scenarios, and reconciles the revenue figures.

`Check` passed all eight targets. `VerifyMath` passed. Both MCP paths enforced `DENIED_PATH`. Detailed outputs and runtime files reside in the separate local pilot folder on OaOa.
