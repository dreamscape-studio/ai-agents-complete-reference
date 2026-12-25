# Worker Task Brief

**Category:** Agent Teams

## Purpose

Brief an agent so delivery is checkable first time.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a task brief for an agent worker. Task: [TASK]. Context: [CONTEXT]. Include numbered task ID placeholder, goal in testable terms, scope and exclusive paths, out-of-scope list, inputs to read first, delivery format (source, tests, report), evidence required, what NOT TESTED must be declared, and blocker reporting format.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A complete brief with evidence and blocker formats.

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
| `[TASK]` | the assigned work |
| `[CONTEXT]` | project background |

## Expected output

A complete brief with evidence and blocker formats.

## Tips and variants

- If done cannot be tested, the brief is not finished.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
