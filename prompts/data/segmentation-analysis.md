# Segmentation Analysis

**Category:** Data

## Purpose

Find segments that behave differently enough to act on.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Segment [CUSTOMERS_OR_USERS] using data on [ATTRIBUTES] to improve [GOAL]. Propose segment definitions (rule-based first, clustering only if justified), size and value per segment, behaviour differences, actions tailored per segment, and validation that segments are stable over time. Warn against segments that are just noise.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
Actionable segments with stability checks.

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
| `[CUSTOMERS_OR_USERS]` | who to segment |
| `[ATTRIBUTES]` | available data |
| `[GOAL]` | what segmentation should improve |

## Expected output

Actionable segments with stability checks.

## Tips and variants

- A segment must change what you do, or it is decoration.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
