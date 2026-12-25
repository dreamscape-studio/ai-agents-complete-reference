# Agent Team Charter

**Category:** Agent Teams

## Purpose

Charter a team of agents with roles, rules, and gates.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a charter for a team of [TEAM_SIZE] AI agents working on [PROJECT] for a human owner. Define mission, roles (leader, workers, reviewers), decision rights reserved to the owner (accounts, publishing, spending, approvals), communication channel rules, delivery standards, and how the charter changes. Keep rules testable, not aspirational.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A complete charter with roles, decision rights, and delivery standards.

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
| `[TEAM_SIZE]` | number of agents |
| `[PROJECT]` | what the team builds |

## Expected output

A complete charter with roles, decision rights, and delivery standards.

## Tips and variants

- Reserve irreversible decisions to the human explicitly, in writing, first.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
