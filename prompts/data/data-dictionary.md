# Data Dictionary Writer

**Category:** Data

## Purpose

Document fields so everyone interprets data the same way.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a data dictionary for [DATASET] with columns [COLUMNS]. For each field: plain-language definition, type and format, allowed values, source system, update frequency, owner, and known quirks. Flag fields whose meaning is ambiguous or contested and suggest the question to resolve them.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A complete dictionary with ambiguities flagged for resolution.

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
| `[DATASET]` | the dataset |
| `[COLUMNS]` | field names |

## Expected output

A complete dictionary with ambiguities flagged for resolution.

## Tips and variants

- Definitions written by data producers and consumers together stick.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
