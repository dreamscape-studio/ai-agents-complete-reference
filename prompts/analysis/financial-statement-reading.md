# Reading Financial Statements

**Category:** Analysis

## Purpose

Read financials for health, not just profit.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse these financial statements for [COMPANY_TYPE]: [STATEMENTS]. Cover profitability quality, cash flow versus profit, debt burden and coverage, working capital behaviour, unusual items, and trends across periods. Translate ratios into plain language, flag questions for management, and state what would worry you most as an owner, lender, or employee.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A plain-language financial health analysis with questions.

Quality checks before you finish:
- Evidence quality is weighed, not merely counted.
- Absolute and relative figures are not confused.
- The recommendation states its own fragility and next evidence to gather.

Constraints:
- Distinguish correlation from causation and flag where data cannot settle the question.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[COMPANY_TYPE]` | business type |
| `[STATEMENTS]` | income, balance sheet, cash flow summaries |

## Expected output

A plain-language financial health analysis with questions.

## Tips and variants

- Profit is an opinion, cash is a fact; reconcile the two.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
