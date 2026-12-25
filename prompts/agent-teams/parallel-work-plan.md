# Parallel Work Plan

**Category:** Agent Teams

## Purpose

Run many agents at once without chaos or duplication.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan parallel execution of [WORK] across [TEAM_SIZE] agents. Include lane assignments, shared resources and locking rules, synchronisation points, how progress is tracked visibly, rebalancing when a lane finishes early or blocks, and integration order. State the maximum work in progress and why that cap exists.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A parallel plan with sync points and work-in-progress cap.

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
| `[WORK]` | the body of work |
| `[TEAM_SIZE]` | agents available |

## Expected output

A parallel plan with sync points and work-in-progress cap.

## Tips and variants

- Whoever finishes takes the next lane; idle agents signal bad decomposition.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
