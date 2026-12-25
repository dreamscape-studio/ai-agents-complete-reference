# Leader Standup Summary

**Category:** Agent Teams

## Purpose

Summarise team state for the owner in one screen.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Summarise my agent team's state for the owner. Lane reports: [REPORTS]. Produce: overall progress in two lines, per-lane status (done, in progress, blocked) with evidence, decisions needing the owner listed separately, risks, and next assignments. Newest information first; do not repeat closed items. Flag any lane silent beyond its check-in cadence. Owner priorities this week: [OWNER_PRIORITIES].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A one-screen summary with owner decisions separated.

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
| `[REPORTS]` | latest worker updates |
| `[OWNER_PRIORITIES]` | what the owner cares about most now |

## Expected output

A one-screen summary with owner decisions separated.

## Tips and variants

- Owner decisions buried in status text get missed; isolate them.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
