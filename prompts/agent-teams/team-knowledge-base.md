# Team Knowledge Base Structure

**Category:** Agent Teams

## Purpose

Organise shared knowledge so agents find truth fast.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a knowledge base for an agent team working on [PROJECT]. Structure: governing rules, project state, lane assignments, decisions log, delivery archive, and lessons learned. Include naming conventions, one-live-copy rule, update triggers (what event updates which file), audit cadence, and how stale content is marked. Prevent duplicate and conflicting copies by design. Team size: [TEAM_SIZE].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A knowledge structure with update triggers and audit cadence.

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
| `[TEAM_SIZE]` | number of agents using it |

## Expected output

A knowledge structure with update triggers and audit cadence.

## Tips and variants

- When decisions change, old texts are corrected like files, same execution.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
