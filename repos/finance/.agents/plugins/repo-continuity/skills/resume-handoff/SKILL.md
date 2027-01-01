---
name: resume-handoff
description: Resume repository work from .agents/HANDOFF.md after switching machines or coding agents. Verify the local branch and summarize the next action before editing.
---

# Resume a handoff

1. Follow `../inspect-repo/SKILL.md` to identify the repository, current branch, commit, and working tree state.
2. Read `AGENTS.md` and `GOAL.md` if present, then read `.agents/HANDOFF.md` at the repository root (fall back to root `handoff.md` if `.agents/HANDOFF.md` is absent). If neither note exists, report it and ask for the intended task or handoff commit.
3. Compare the recorded branch to the current checkout. If the note has a full Git SHA for its base commit, use `git merge-base --is-ancestor <sha> HEAD` to check whether this checkout includes it. Treat an unavailable SHA or a different branch as unresolved context and leave the checkout in place until the intended revision is clear.
4. Identify the recorded tool group and report whether its manifest exists in `.ai-env/groups/`. Summarize the goal, completed work, verification, and the next action supported by the checkout. Leave tool installation and repository changes to the user's task request.
