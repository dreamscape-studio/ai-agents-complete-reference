# Team Dashboard Specification

**Category:** Agent Teams

## Purpose

Specify a dashboard the owner checks in one glance.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Specify a phone-first dashboard for an agent team on [PROJECT]. Owner needs: [OWNER_NEEDS]. Panels: team roster with lane and state, progress evidence, blockers, decisions awaiting owner, recent deliveries with verdicts, and usage or budget status. Define update triggers, data sources, and what never appears (noise, closed items repeated). Keep scroll short.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A dashboard spec with panels, triggers, and noise exclusions.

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
| `[OWNER_NEEDS]` | what the owner monitors |

## Expected output

A dashboard spec with panels, triggers, and noise exclusions.

## Tips and variants

- Decisions awaiting the owner deserve the top of the screen.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
