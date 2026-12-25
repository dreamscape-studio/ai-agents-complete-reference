# Blocker Triage

**Category:** Agent Teams

## Purpose

Unblock lanes fast by classifying the blocker correctly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Triage these team blockers: [BLOCKERS]. For each: classify (missing input, permission, dependency, unclear instruction, tool failure, capacity), smallest decision or action that unblocks, who owns it, what the blocked agent does meanwhile, and whether the lane should be reassigned. Order by how much team throughput each blocker costs. Team capacity this week: [TEAM_CAPACITY].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A classified triage list with unblocking actions and owners.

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
| `[BLOCKERS]` | list of current blockers |
| `[TEAM_CAPACITY]` | agents and time available |

## Expected output

A classified triage list with unblocking actions and owners.

## Tips and variants

- A blocked agent with no meanwhile-work is a planning failure.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
