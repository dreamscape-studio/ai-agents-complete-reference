# Reviewer Checklist

**Category:** Agent Teams

## Purpose

Review another agent's delivery rigorously and fairly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a reviewer checklist for deliveries in [PROJECT_TYPE]. Cover: claim versus evidence match, tests actually run with results shown, scope respected, no duplicated or dead code, documentation updated, NOT TESTED declared honestly, and security or licence issues. Include verdict format: accept, or numbered fixes with problem, impact, and correct pattern, then recheck. Delivery under review: [DELIVERY_SUMMARY].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A reviewer checklist with a numbered-fix verdict format.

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
| `[PROJECT_TYPE]` | software, content, research, design |
| `[DELIVERY_SUMMARY]` | what was delivered and claimed |

## Expected output

A reviewer checklist with a numbered-fix verdict format.

## Tips and variants

- Executor is never reviewer; independence is the point.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
