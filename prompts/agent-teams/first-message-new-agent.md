# First Message for a New Agent

**Category:** Agent Teams

## Purpose

Write the universal first message every new agent receives.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a universal first message for new agents joining [TEAM] working on [PROJECT]. Include: identity and naming, group-only coordination rule, check-in cadence and pulse format, delivery and evidence standards, decision rights reserved to the owner, permanent prohibitions, where governing knowledge lives, and the first bounded task pattern. Keep it complete yet readable in one sitting, with placeholders for agent number.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A complete first message with placeholders for each new agent.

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
| `[TEAM]` | team name |
| `[PROJECT]` | the work |

## Expected output

A complete first message with placeholders for each new agent.

## Tips and variants

- Update the message as the system evolves and resend it; stale onboarding breeds drift.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
