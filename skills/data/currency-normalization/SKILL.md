---
name: currency-normalization
description: "Use when: Amounts in mixed currencies/units need comparable values."
license: MIT
---

# Currency Normalization

## When to use

Amounts in mixed currencies/units need comparable values.

## Inputs

Amount fields; currency codes; FX rate source/dates.

## Steps

1. Separate amount, currency code, and scale (units vs thousands)
2. Convert with dated FX rates matching transaction date
3. Round only at presentation, keep full precision stored
4. Record rate source and date per conversion
5. Reconcile converted totals against source reports

## Output

Comparable amounts with dated FX provenance.

## Quality checks

- Scale handled
- rate date = transaction date
- totals reconcile

## Limits

Today's FX rate applied to historical amounts rewrites history.
