# Agent Backlog Management

**Category:** Agent Teams

## Purpose

Keep a queue where finishing means taking the next item.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design backlog management for an agent team on [PROJECT]. Include item format (goal, lane, size, dependencies, reviewer), prioritisation rules, work-in-progress cap, how blocked items are parked without disappearing, definition of ready and done, and the leader's grooming cadence. No deadlines on tasks; a continuous queue instead, with ageing visibility. Team size: [TEAM_SIZE].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A queue system with ready and done definitions and ageing visibility.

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
| `[TEAM_SIZE]` | number of agents pulling work |

## Expected output

A queue system with ready and done definitions and ageing visibility.

## Tips and variants

- Ageing items surface neglect; deadlines only surface anxiety.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
