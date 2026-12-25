# Agent Handoff Note

**Category:** Agent Teams

## Purpose

Hand work between agents without losing state.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a handoff note template for transferring [WORK_TYPE] between agents. Fields: task ID and goal, current state with evidence, files touched, decisions made and why, open questions, next exact step, known traps, and what not to redo. Include a filled example based on this situation: [SITUATION].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A handoff template plus a filled example.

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
| `[WORK_TYPE]` | code, research, content |
| `[SITUATION]` | example handoff |

## Expected output

A handoff template plus a filled example.

## Tips and variants

- The next exact step is the most valuable line in any handoff.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
