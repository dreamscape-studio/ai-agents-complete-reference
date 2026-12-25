# Task Decomposition Into Lanes

**Category:** Agent Teams

## Purpose

Split work into parallel lanes that do not collide.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Decompose [PROJECT] into parallel work lanes for [TEAM_SIZE] agents. For each lane: goal, exclusive files or areas it owns, inputs needed, deliverable definition, reviewer (never the executor), and dependencies on other lanes. Sequence integration points and flag work that must stay serial. Balance lane sizes so nobody idles.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A lane map with exclusive ownership and integration points.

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
| `[PROJECT]` | the overall work |
| `[TEAM_SIZE]` | agents available |

## Expected output

A lane map with exclusive ownership and integration points.

## Tips and variants

- Exclusive paths prevent merge conflicts better than any tool.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
