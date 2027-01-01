---
name: inspect-repo
description: Check the current Git repository before switching machines or resuming work. Report the branch, commit, upstream, and working tree state.
---

# Inspect a repository

1. Run `git rev-parse --show-toplevel` to identify the repository. If the command fails, ask for the repository path and stop the inspection.
2. From the repository root, run `git status --short --branch --ahead-behind` and `git rev-parse --short HEAD`. Report detached HEAD or a repository with no commits explicitly.
3. If the branch has an upstream, report the ahead and behind counts from `git status` as relative to the locally known upstream ref. Report a missing upstream separately.
4. Summarize the branch, commit, local changes, and whether `.agents/HANDOFF.md` exists. Read only file names from Git status by default. Leave fetch, branch changes, commits, and pushes to a separate request.
