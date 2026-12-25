# Resolving Agent Disagreements

**Category:** Agent Teams

## Purpose

Settle technical disagreements between agents with evidence.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Two agents disagree on [DECISION] for [PROJECT]. Position A: [POSITION_A]. Position B: [POSITION_B]. Structure a resolution: restate both fairly, identify the testable claim in each, design the smallest experiment or evidence check that decides, set a decision deadline, and record the outcome and reasoning in the decisions log either way.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A resolution process decided by a named evidence check.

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
| `[DECISION]` | the contested choice |
| `[PROJECT]` | context |
| `[POSITION_A]` | first view |
| `[POSITION_B]` | second view |

## Expected output

A resolution process decided by a named evidence check.

## Tips and variants

- Record losing arguments too; context changes and they may win later.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
