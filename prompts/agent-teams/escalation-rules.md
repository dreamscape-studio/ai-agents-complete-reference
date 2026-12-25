# Escalation Rules

**Category:** Agent Teams

## Purpose

Define when agents stop and ask instead of pushing on.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Define escalation rules for an agent team working on [PROJECT]. Cover: permission or approval cards, account or spending decisions, ambiguous instructions, repeated failures, scope conflicts between lanes, and anything irreversible. For each: stop condition, who is notified, what information accompanies the escalation, and what safe work continues meanwhile. Owner availability: [OWNER_AVAILABILITY].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A stop-and-ask rulebook with notification formats.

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
| `[OWNER_AVAILABILITY]` | when and how the owner can decide |

## Expected output

A stop-and-ask rulebook with notification formats.

## Tips and variants

- Escalating early is competence; silent struggle is the failure.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
