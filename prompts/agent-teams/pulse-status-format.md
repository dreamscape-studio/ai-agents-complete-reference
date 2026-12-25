# Pulse Status Format

**Category:** Agent Teams

## Purpose

Standardise status pulses so silence is meaningful.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a status pulse format for agents checking in every [CADENCE] on [PROJECT]. Fields: lane and task ID, state (working, blocked, done), evidence since last pulse, unread or pending items count, next step, and help needed. Keep it under [LENGTH] lines. Define what the leader does on a missing pulse and how busy pulses differ from idle ones.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A compact pulse format with missing-pulse handling.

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
| `[CADENCE]` | check-in interval |
| `[PROJECT]` | team's work |
| `[LENGTH]` | maximum lines |

## Expected output

A compact pulse format with missing-pulse handling.

## Tips and variants

- A pulse without evidence is a heartbeat, not progress.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
