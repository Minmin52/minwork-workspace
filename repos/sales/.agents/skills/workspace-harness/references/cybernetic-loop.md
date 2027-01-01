# Cybernetic Execution Loop

1. **Initialize:** Read target `AGENTS.md`, `GOAL.md`, `harness.json`, and rolling `<= 2 KB` handoff.
2. **Retrieve:** Call `workspace-harness` MCP (`harness_search` / `harness_open_evidence` / `harness_trace_path`) to pull hash-verified evidence and review upstream/downstream handshakes.
3. **Plan:** Define minimal edits scoped to the target repository. Review profile invariants before changing files.
4. **Act:** Apply targeted edits. Keep synthetic figures marked `[SIMULATED]` and preserve exact module/KPI/source IDs.
5. **Verify:** Run `env-harness.ps1 Check -Repo <name>` and `VerifyMath` (for numeric edits).
6. **Self-Correct:** Read the structured JSON remediation (`code`, `file`, `violated_invariant`, `why`, `fix_command_or_edit`) and resolve root causes until `0` issues remain.
7. **Handoff:** Archive milestones in `Records/Delivery_History.md`, trim rolling handoff to `<= 2048` bytes, and commit cleanly.