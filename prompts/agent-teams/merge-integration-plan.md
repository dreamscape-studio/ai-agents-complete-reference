# Merge and Integration Plan

**Category:** Agent Teams

## Purpose

Integrate lane deliveries into one tree safely.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan integration of lane deliveries into the main [PROJECT] tree. Deliveries pending: [DELIVERIES]. Include merge order by dependency, conflict resolution ownership, test suite run after each merge, version and changelog updates, rollback if integration breaks, and the single integration authority rule. Record measured results, not summaries of summaries.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
An integration sequence with testing and rollback per merge.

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
| `[PROJECT]` | the project |
| `[DELIVERIES]` | pending lane outputs |

## Expected output

An integration sequence with testing and rollback per merge.

## Tips and variants

- One integration authority; many mergers means no owner when it breaks.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
