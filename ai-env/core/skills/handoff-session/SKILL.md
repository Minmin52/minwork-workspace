---
name: handoff-session
description: >-
  Use this skill to pause work on minwork or oaoa and write .agents/HANDOFF.md
  (or update an existing root handoff.md). Another machine or coding agent
  (Antigravity or Codex CLI) reads that file to resume work.
---

# Session Handoff Skill

Capture the active working state of the current project so another session on `minwork` or `oaoa` can resume with minimal token overhead.

## Steps

1. **Inspect repository state** (if inside a Git repository):
   - Check current branch, HEAD SHA, and modified/untracked files (`git status --short`, `git rev-parse HEAD`).
2. **Choose target handoff file**:
   - Update existing root `handoff.md` in place if the repo uses it instead of `.agents/HANDOFF.md`.
   - Otherwise create or update `.agents/HANDOFF.md`.
3. **Keep a strict `<= 2 KB` (`~45` lines) rolling cap**:
   - Keep only active state, current verification, open blockers, and immediate next steps.
   - Move older completed milestones to a changelog/archive doc (such as `Records/Delivery_History.md`) instead of appending indefinitely.
   - Use this concise structure:

```markdown
# Session Handoff

- **Updated:** <YYYY-MM-DD HH:mm>
- **Machine:** <minwork | oaoa>
- **Agent:** <Antigravity | Codex CLI>
- **Branch:** <current git branch>
- **Base commit:** <full HEAD SHA before writing the note>
- **Tool group:** <name from .ai-env/groups/ or note if none>

## Goal
<Link to GOAL.md if present, plus 1-2 sentences on active task.>

## Active State & Verification
- <Concise verified state; link archive for older milestones.>

## Open Issues
- <Blockers or key decisions.>

## Next Steps
1. <Exact first action when resuming.>
```

4. **Stay secret-free and note sync state**:
   - Never include API keys, passwords, tokens, or `.env` values.
   - Record the branch to fetch, the tool group to apply, and any local-only changes.
