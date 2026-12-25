# Metric Anomaly Explanation

**Category:** Data

## Purpose

Explain a sudden metric move methodically.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Our metric [METRIC] moved from [BEFORE] to [AFTER] around [WHEN]. Changes I know of: [KNOWN_CHANGES]. Give a diagnostic checklist ordered by likelihood: tracking or definition changes, traffic mix shifts, seasonality, product changes, external events. For each, the exact check to run and what result confirms it. End with how to communicate uncertainty to stakeholders.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A ranked diagnostic checklist with stakeholder communication guidance.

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
| `[METRIC]` | the metric |
| `[BEFORE]` | previous level |
| `[AFTER]` | new level |
| `[WHEN]` | when it changed |
| `[KNOWN_CHANGES]` | releases, campaigns, incidents |

## Expected output

A ranked diagnostic checklist with stakeholder communication guidance.

## Tips and variants

- Check instrumentation first; broken tracking mimics every crisis.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
