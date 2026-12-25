# Duplicate Work Prevention

**Category:** Agent Teams

## Purpose

Stop two agents building the same thing.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design duplicate-work prevention for a team on [PROJECT] with lanes [LANES]. Include a visible work registry, claiming protocol before starting, how to check for existing implementations or documents, naming conventions that make duplicates findable, and what happens when duplication is discovered mid-flight. One canonical home per capability.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A claiming and registry protocol preventing duplication.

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
| `[PROJECT]` | the work |
| `[LANES]` | current lane list |

## Expected output

A claiming and registry protocol preventing duplication.

## Tips and variants

- Search before building; the registry only works if checking is mandatory.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
