# KPI Dashboard Specification

**Category:** Business

## Purpose

Specify a dashboard that drives decisions, not decoration.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Specify a KPI dashboard for [TEAM_OR_BUSINESS] reviewed [CADENCE]. Decisions it must support: [DECISIONS]. For each metric: definition, formula, data source, target, alert threshold, and the action triggered when it moves. Limit to metrics someone acts on; list vanity metrics to exclude and why.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A metric-by-metric spec with definitions, thresholds, and triggered actions.

Quality checks before you finish:
- Costs include the owner's time and salary where relevant.
- Recommendations name the condition that would change them.
- Nothing depends on a single optimistic assumption.

Constraints:
- Flag anything needing a qualified professional (legal, tax, accounting) instead of presenting it as settled.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[TEAM_OR_BUSINESS]` | who uses it |
| `[CADENCE]` | how often reviewed |
| `[DECISIONS]` | choices the dashboard informs |

## Expected output

A metric-by-metric spec with definitions, thresholds, and triggered actions.

## Tips and variants

- Every metric needs an owner and an action, or it is wallpaper.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
