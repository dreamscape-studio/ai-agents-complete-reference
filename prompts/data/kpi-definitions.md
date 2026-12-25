# KPI Definitions Workshop

**Category:** Data

## Purpose

Define KPIs precisely enough to end arguments.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Define KPIs for [TEAM_OR_BUSINESS] around goals [GOALS]. For each KPI: exact formula, inclusions and exclusions, data source, reporting cadence, owner, target-setting method, and how it could be gamed with a guard metric. Limit to KPIs that drive action; park the rest as diagnostics.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
Precise KPI definitions with gaming guards.

Quality checks before you finish:
- Totals reconcile with the source data and filters are disclosed.
- Uncertainty, bias, and missing data are stated in plain language.
- No personal data is exposed; aggregation is preferred when sharing.

Constraints:
- Never silently delete outliers or records; document every exclusion and its effect.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[TEAM_OR_BUSINESS]` | who is measured |
| `[GOALS]` | objectives |

## Expected output

Precise KPI definitions with gaming guards.

## Tips and variants

- If two people compute it differently, the definition is not done.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
