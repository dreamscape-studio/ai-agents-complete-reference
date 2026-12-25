# Privacy-Safe Data Sharing

**Category:** Data

## Purpose

Share data usefully without exposing people.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I need to share [DATASET] with [RECIPIENT] for [PURPOSE]. It contains [SENSITIVE_FIELDS]. Advise on minimisation (fields and rows to drop), anonymisation or aggregation options with re-identification risks, access controls, retention and deletion terms, and documentation to include. Flag where legal or compliance review is essential; this is general guidance, not legal advice.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A minimisation and protection plan with compliance flags.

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
| `[RECIPIENT]` | who receives it |
| `[PURPOSE]` | why |
| `[SENSITIVE_FIELDS]` | personal or sensitive columns |

## Expected output

A minimisation and protection plan with compliance flags.

## Tips and variants

- Aggregated data answers most questions with a fraction of the risk.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
