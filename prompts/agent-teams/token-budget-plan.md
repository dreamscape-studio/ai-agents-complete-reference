# Token and Effort Budget Plan

**Category:** Agent Teams

## Purpose

Budget agent effort so work finishes before limits hit.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan effort budgeting for an agent team on [PROJECT] with usage limits [LIMITS]. Define reporting thresholds (for example at 90 and 95 percent consumed), what each agent does at each threshold, how work is redistributed, state-saving requirements before stopping, and how the leader tracks consumption without guessing. Include measured cost of routine check-ins.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
Threshold rules with redistribution and state-saving steps.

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
| `[LIMITS]` | usage caps and renewal cycle |

## Expected output

Threshold rules with redistribution and state-saving steps.

## Tips and variants

- Agents report measured usage, never vibes, before limits bite.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
