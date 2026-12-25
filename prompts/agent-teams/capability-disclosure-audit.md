# Capability Disclosure Audit

**Category:** Agent Teams

## Purpose

Surface what the leader can do that agents cannot.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Audit capabilities for an agent team on [PROJECT]: tools, accounts, connectors, and permissions held by the leader versus workers. Produce a table of who can do what, tasks that must route to the leader, workarounds for agent limitations, and how new capabilities are tested, documented, and announced to the team in the same execution they appear. Team roles: [TEAM_ROLES].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A capability table with routing rules and announcement process.

Quality checks before you finish:
- Passed, failed, and not-run states are reported separately, never merged into 'verified'.
- Numbers are measured this run with their source, not copied from summaries.
- Blockers name the exact obstacle, what was tried, and the smallest decision needed.

Constraints:
- No agent expands its own scope, touches the owner's accounts, or weakens a quality gate to pass it.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[PROJECT]` | team's work |
| `[TEAM_ROLES]` | leader, worker, and reviewer roles present |

## Expected output

A capability table with routing rules and announcement process.

## Tips and variants

- Undisclosed capabilities become bottlenecks nobody can see.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
