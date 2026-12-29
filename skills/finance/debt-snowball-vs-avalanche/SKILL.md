---
name: debt-snowball-vs-avalanche
description: "Use to compare smallest-balance-first versus highest-rate-first payoff orders."
license: MIT
---

# Debt Snowball Vs Avalanche

## When to use

Use to compare smallest-balance-first versus highest-rate-first payoff orders.

## Inputs

- Debt list with balances and rates
- extra monthly amount
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Simulate snowball order and note first debt cleared date.
2. Simulate avalanche order and note total interest saved.
3. Compare motivation value of early wins versus interest cost.
4. Choose one and write the reason so you stick to it.
5. Revisit only if a debt rate changes materially.

## Output

A comparison table and a chosen payoff order with rationale.

## Quality checks

- Both orders simulated with same extra amount.
- Interest difference quantified.
- Choice reason written.

## Limits

- Educational and organisational only: this skill explains concepts and helps organise numbers. It is not personalised investment, tax, legal, insurance, or debt advice, and it must not recommend a specific security, fund, loan, or policy for a specific person.
- Rates, tax rules, benefits, and product terms change and vary by country and provider. Verify every figure against official or provider sources before acting.
- For decisions affecting retirement, tax filing, borrowing, insurance cover, or an estate, consult a qualified, licensed professional in the relevant jurisdiction.
- Worked examples use stated assumptions; past performance does not guarantee future results, and projections are illustrations, not promises.
