# Analysis Questions for SQL

**Category:** Data

## Purpose

Turn business questions into a query plan.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
For a database with tables [TABLES] in a [DOMAIN] business, propose ten analysis questions worth answering, from basic to advanced. For each: the business decision it informs, tables and joins needed, and the SQL techniques involved. Order by value for a team that currently reports only [CURRENT_REPORTING].

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
Ten decision-linked analysis questions with query sketches.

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
| `[TABLES]` | schema summary |
| `[DOMAIN]` | business type |
| `[CURRENT_REPORTING]` | what is already measured |

## Expected output

Ten decision-linked analysis questions with query sketches.

## Tips and variants

- A question without a decision attached is trivia with joins.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
