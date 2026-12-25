# Outlier Investigation

**Category:** Data

## Purpose

Decide whether outliers are errors, signals, or the story.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
These values look like outliers in [DATASET]: [OUTLIERS]. Context: [CONTEXT]. Help me investigate: possible causes (entry error, unit change, genuine extreme, fraud signal), checks to distinguish them, and treatment options (keep, cap, exclude, analyse separately) with consequences for conclusions. Recommend a documented decision.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
An investigation path with a documented treatment decision.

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
| `[DATASET]` | the data |
| `[OUTLIERS]` | the extreme values |
| `[CONTEXT]` | how data was collected |

## Expected output

An investigation path with a documented treatment decision.

## Tips and variants

- Deleting outliers to make results pretty is how scandals start.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
