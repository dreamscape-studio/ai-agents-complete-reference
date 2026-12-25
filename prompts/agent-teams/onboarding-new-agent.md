# Onboarding a New Agent

**Category:** Agent Teams

## Purpose

Bring a new agent to productive, rule-abiding work fast.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create an onboarding sequence for a new agent joining [TEAM] to work on [PROJECT]. Include the universal first message contents (identity, rules, cadence, where knowledge lives), a first bounded task that proves the delivery format, who reviews it, common beginner mistakes to pre-empt, and a checklist the leader verifies before assigning real lanes.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
An onboarding sequence with first task and leader checklist.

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
| `[TEAM]` | the team |
| `[PROJECT]` | the work |

## Expected output

An onboarding sequence with first task and leader checklist.

## Tips and variants

- The first task teaches the system; make it small and fully reviewed.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
