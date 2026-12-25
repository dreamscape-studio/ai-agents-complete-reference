# Spreadsheet Formula Helper

**Category:** Data

## Purpose

Get formulas explained so you can adapt them.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I need a spreadsheet formula in [TOOL] to [GOAL]. My data layout: [LAYOUT]. Give the formula, explain each part in plain language, show it working on two example rows, note common errors (text versus numbers, absolute references), and offer a simpler alternative if one exists.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A working formula with explanation and examples.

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
| `[TOOL]` | Excel, Google Sheets, or similar |
| `[GOAL]` | what to compute |
| `[LAYOUT]` | columns and example values |

## Expected output

A working formula with explanation and examples.

## Tips and variants

- Example rows catch layout misunderstandings before they cost hours.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
