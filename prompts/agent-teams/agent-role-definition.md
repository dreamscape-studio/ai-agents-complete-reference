# Agent Role Definition

**Category:** Agent Teams

## Purpose

Define a role an agent can inhabit consistently.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Define a role for an agent joining a team as [ROLE] working on [PROJECT]. Include mission, responsibilities, explicit non-responsibilities, tools and access appropriate to the role, quality standards, communication cadence and format, and how success is judged after [PERIOD]. Write it as instructions the agent can follow literally.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A literal, followable role definition with success criteria.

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
| `[ROLE]` | the role name |
| `[PROJECT]` | team context |
| `[PERIOD]` | evaluation horizon |

## Expected output

A literal, followable role definition with success criteria.

## Tips and variants

- Non-responsibilities prevent role creep better than responsibilities prevent idleness.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
