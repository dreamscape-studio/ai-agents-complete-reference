---
name: mortgage-affordability-estimator
description: "Use to estimate a home price and payment that fit a household budget."
license: MIT
---

# Mortgage Affordability Estimator

## When to use

Use to estimate a home price and payment that fit a household budget.

## Inputs

- Income
- debts
- deposit
- rate estimate
- taxes and insurance estimates
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Compute payment including principal, interest, tax, and insurance.
2. Check payment against income ratios lenders commonly use.
3. Add maintenance and utilities to true monthly cost.
4. Stress-test at a rate two points higher.
5. Keep emergency fund intact after deposit and closing costs.

## Output

An affordability estimate with full monthly cost and stress test.

## Quality checks

- Tax and insurance included.
- Maintenance counted.
- Emergency fund preserved.

## Limits

- Educational and organisational only: this skill explains concepts and helps organise numbers. It is not personalised investment, tax, legal, insurance, or debt advice, and it must not recommend a specific security, fund, loan, or policy for a specific person.
- Rates, tax rules, benefits, and product terms change and vary by country and provider. Verify every figure against official or provider sources before acting.
- For decisions affecting retirement, tax filing, borrowing, insurance cover, or an estate, consult a qualified, licensed professional in the relevant jurisdiction.
- Worked examples use stated assumptions; past performance does not guarantee future results, and projections are illustrations, not promises.
