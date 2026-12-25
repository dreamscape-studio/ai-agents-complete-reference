# Evidence Standard for Deliveries

**Category:** Agent Teams

## Purpose

Set the bar for what counts as proof of done.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Define an evidence standard for [PROJECT_TYPE] deliveries. Cover: tests with exact commands and results, screenshots at real size for interfaces, measurements with sources, strength labels (unit, integration, real-device, not run) never collapsed into verified, and how planted-bug checks prove tests can fail. Include examples of acceptable and unacceptable evidence. Risk level if wrong: [RISK_LEVEL].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A labelled evidence standard with examples.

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
| `[PROJECT_TYPE]` | software, design, research |
| `[RISK_LEVEL]` | consequence of a false done claim |

## Expected output

A labelled evidence standard with examples.

## Tips and variants

- A check counts only after it has failed once on a planted bug.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
