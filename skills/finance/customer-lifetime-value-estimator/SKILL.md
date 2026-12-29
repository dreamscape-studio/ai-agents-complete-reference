---
name: customer-lifetime-value-estimator
description: "Use to estimate customer lifetime value from retention and margin."
license: MIT
---

# Customer Lifetime Value Estimator

## When to use

Use to estimate customer lifetime value from retention and margin.

## Inputs

- Average revenue per customer
- gross margin
- churn or retention rate
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Estimate average customer lifetime from churn rate.
2. Multiply periodic margin by lifetime for gross LTV.
3. Adjust for discounting if lifetime is long.
4. Segment LTV by channel or plan where data allows.
5. Compare LTV with acquisition cost ratio and its health.

## Output

An LTV estimate by segment with LTV-to-CAC ratio.

## Quality checks

- Lifetime from churn, not guessed.
- Margin, not revenue.
- Segmented where possible.

## Limits

- Educational and organisational only: this skill explains concepts and helps organise numbers. It is not personalised investment, tax, legal, insurance, or debt advice, and it must not recommend a specific security, fund, loan, or policy for a specific person.
- Rates, tax rules, benefits, and product terms change and vary by country and provider. Verify every figure against official or provider sources before acting.
- For decisions affecting retirement, tax filing, borrowing, insurance cover, or an estate, consult a qualified, licensed professional in the relevant jurisdiction.
- Worked examples use stated assumptions; past performance does not guarantee future results, and projections are illustrations, not promises.
