---
name: expense-report-automation
description: "Use when assembling expense reports from receipts and card transactions automatically."
license: MIT
---

# Expense Report Automation

## When to use

Expense claims take hours and receipts go missing.

## Inputs

- Expense policy
- Receipt sources
- Card feeds
- Approval chain

## Steps

1. Match card transactions to receipt images automatically
2. Categorise by policy rules and flag out-of-policy items
3. Assemble reports by period with totals per category
4. Route for approval with receipts attached
5. Export to accounting in its required format

## Output

Expense reports assembled with matched receipts.

## Quality checks

- Every claim has a receipt or explanation
- Policy violations flagged before approval
- Totals reconcile with card statements

## Limits

- Expense policy and tax rules govern what is claimable
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
