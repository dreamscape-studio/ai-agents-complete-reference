# Review, Fix, Recheck Loop

**Category:** Agent Teams

## Purpose

Close the loop so fixes are verified, not assumed.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a review-fix-recheck loop for [PROJECT] deliveries. Steps: reviewer issues numbered fixes, executor fixes and reports per number, reviewer rechecks each fix against evidence, new issues found during recheck are numbered separately, and closure requires explicit acceptance. Define maximum rounds before escalation and how the loop is recorded. Use at most [MAX_ROUNDS] rounds before escalation.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A closed-loop protocol with escalation after set rounds.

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
| `[MAX_ROUNDS]` | round limit, for example three |

## Expected output

A closed-loop protocol with escalation after set rounds.

## Tips and variants

- A fix is not done when applied; it is done when rechecked.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
