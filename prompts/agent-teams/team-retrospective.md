# Agent Team Retrospective

**Category:** Agent Teams

## Purpose

Run a retrospective that changes the system, not just moods.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Facilitate a retrospective for an agent team after [MILESTONE] on [PROJECT]. Inputs: [INPUTS]. Structure: what the evidence shows went well, where work stalled or duplicated, root causes, three system changes with owners and effective dates, and rules or templates to update. Distinguish agent mistakes from system design flaws.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A retrospective producing owned system changes.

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
| `[MILESTONE]` | completed phase |
| `[PROJECT]` | the work |
| `[INPUTS]` | reports, metrics, incidents |

## Expected output

A retrospective producing owned system changes.

## Tips and variants

- Fix the system that allowed the mistake, not only the agent who made it.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
