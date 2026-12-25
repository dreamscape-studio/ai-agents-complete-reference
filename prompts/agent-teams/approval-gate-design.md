# Approval Gate Design

**Category:** Agent Teams

## Purpose

Place human approvals where irreversibility lives.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design approval gates for an agent team on [PROJECT]. Classify actions by reversibility and blast radius: free to execute, leader-approved, owner-approved (accounts, publishing, spending, deletions). For each class give examples, the approval request format with exact payload shown, and audit logging. Minimise owner interruptions without removing owner control. Owner risk tolerance: [RISK_TOLERANCE].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
An action classification with approval formats and audit rules.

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
| `[RISK_TOLERANCE]` | how much autonomy the owner wants to grant |

## Expected output

An action classification with approval formats and audit rules.

## Tips and variants

- Show the exact payload before sending; approval without payload is theatre.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
