---
name: invoice-generation-automation
description: "Use when generating invoices from orders, timesheets, or subscriptions automatically."
license: MIT
---

# Invoice Generation Automation

## When to use

Manual invoicing is slow or error-prone.

## Inputs

- Billing data source
- Invoice template and numbering
- Tax rules
- Payment terms

## Steps

1. Define required fields and numbering sequence with no gaps
2. Pull line items from the source system, not retyping
3. Calculate taxes per current rules for the jurisdiction
4. Generate PDF and record sent date and amount
5. Flag overdue invoices for follow-up automatically

## Output

Invoice generation flow with numbering and overdue flags.

## Quality checks

- Numbers sequential without duplicates
- Tax calculated per current rules
- Every invoice traceable to its source order

## Limits

- Tax and invoicing law varies
- Confirm requirements with an accountant
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
