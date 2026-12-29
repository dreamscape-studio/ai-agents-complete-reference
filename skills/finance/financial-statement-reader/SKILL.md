---
name: financial-statement-reader
description: "Use to read a set of financial statements in a sensible order."
license: MIT
---

# Financial Statement Reader

## When to use

Use to read a set of financial statements in a sensible order.

## Inputs

- Income statement
- balance sheet
- cash flow statement
- notes
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Start with cash flow: does profit turn into cash.
2. Read income statement for revenue growth and margin trend.
3. Read balance sheet for debt, liquidity, and working capital.
4. Read notes for accounting choices and one-off items.
5. List questions the statements raise but do not answer.

## Output

A statement reading summary with questions list.

## Quality checks

- Cash checked against profit.
- Notes read, not skipped.
- Open questions listed.

## Limits

- Educational and organisational only: this skill explains concepts and helps organise numbers. It is not personalised investment, tax, legal, insurance, or debt advice, and it must not recommend a specific security, fund, loan, or policy for a specific person.
- Rates, tax rules, benefits, and product terms change and vary by country and provider. Verify every figure against official or provider sources before acting.
- For decisions affecting retirement, tax filing, borrowing, insurance cover, or an estate, consult a qualified, licensed professional in the relevant jurisdiction.
- Worked examples use stated assumptions; past performance does not guarantee future results, and projections are illustrations, not promises.
