# Dashboard Specification

**Category:** Data

## Purpose

Specify a dashboard around decisions and alerts.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Specify a dashboard for [TEAM] monitoring [AREA], reviewed [CADENCE]. Decisions supported: [DECISIONS]. For each panel: metric definition, visualisation, target or threshold, drill-down path, and refresh rate. Include layout priority (what is seen first), alert rules, and metrics to deliberately exclude.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A panel-by-panel dashboard spec with alerts and exclusions.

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
| `[TEAM]` | dashboard users |
| `[AREA]` | what is monitored |
| `[CADENCE]` | review rhythm |
| `[DECISIONS]` | choices it informs |

## Expected output

A panel-by-panel dashboard spec with alerts and exclusions.

## Tips and variants

- If everything is red, nothing is; thresholds need owners and actions.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
