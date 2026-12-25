# Delivery Report Review

**Category:** Agent Teams

## Purpose

Judge a delivery report against its own claims.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review this delivery report: [REPORT]. Check: every claim has evidence, numbers are measured this run with sources, passed, failed, and not-run states are separated, NOT TESTED items are explicit, scope matches the brief, and follow-ups are owned. Output verdict with numbered findings, each citing the report line it concerns. Original brief: [ORIGINAL_BRIEF].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A verdict with line-cited findings on evidence quality.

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
| `[REPORT]` | the delivery report text |
| `[ORIGINAL_BRIEF]` | what was asked for, with scope |

## Expected output

A verdict with line-cited findings on evidence quality.

## Tips and variants

- Green summaries without evidence are claims, not results.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
