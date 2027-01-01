# Goal

Manage repositories, skills, and plugins as named workflow groups. Record a reviewed group from the current repo on machine A and sync it through Git. Apply that group on machine B with Codex or Antigravity. Prove the workflow in `ai-env` before adopting it in other repos.

## Acceptance criteria

- Use ai-env as the shared source. Choose Common or Repo before installing or capturing each set of tools.
- Open two separate repos in each client's test profile. Each repo should expose the common and its own private tools, with its sibling's private tools absent.

- Inventory installed plugins and standalone skills for the selected client. Capture only the selected items into the repo and record plugin versions.
- Machine B receives the selected group through Git. Both clients can use the same portable plugin and checked-in standalone skills. `env-repo Apply` installs a client-specific plugin only on its supported client.
- Reapplying a synchronized group leaves matching installations alone. A failed Git command, a missing skill, or a plugin version mismatch gives a failure instead of a successful verification message.
- Repository `AGENTS.md` points to the durable goal and the current handoff. The handoff records the group, working revision or base commit, verification, and the next concrete action.
