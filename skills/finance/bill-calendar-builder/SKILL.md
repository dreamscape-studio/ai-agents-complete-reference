---
name: bill-calendar-builder
description: "Use to map bill due dates against paydays to avoid late fees."
license: MIT
---

# Bill Calendar Builder

## When to use

Use to map bill due dates against paydays to avoid late fees.

## Inputs

- Bills with due dates and amounts
- pay schedule
- account balances
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. List bills with due date, amount variability, and autopay status.
2. Plot against paydays to find tight weeks.
3. Move due dates or split payments where providers allow.
4. Set autopay for fixed bills and alerts for variable ones.
5. Keep a minimum buffer balance defined in writing.

## Output

A bill calendar with autopay and alert setup.

## Quality checks

- Tight weeks identified.
- Variable bills alerted.
- Buffer defined.

## Limits

- Educational and organisational only: this skill explains concepts and helps organise numbers. It is not personalised investment, tax, legal, insurance, or debt advice, and it must not recommend a specific security, fund, loan, or policy for a specific person.
- Rates, tax rules, benefits, and product terms change and vary by country and provider. Verify every figure against official or provider sources before acting.
- For decisions affecting retirement, tax filing, borrowing, insurance cover, or an estate, consult a qualified, licensed professional in the relevant jurisdiction.
- Worked examples use stated assumptions; past performance does not guarantee future results, and projections are illustrations, not promises.
