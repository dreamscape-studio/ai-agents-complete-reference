---
name: receipt-scanning-workflow
description: "Use when digitising receipts into searchable, categorised expense records."
license: MIT
---

# Receipt Scanning Workflow

## When to use

Paper receipts pile up and expenses are hard to prove.

## Inputs

- Receipt volume
- Scanner or phone app
- Expense categories
- Retention requirements

## Steps

1. Capture receipts the same day with a phone scan
2. Extract date, vendor, and amount with OCR, then verify
3. File by month and category with consistent names
4. Link receipts to expense or bank records
5. Back up the archive with the same care as financial records

## Output

A searchable receipt archive linked to expenses.

## Quality checks

- Every receipt legible and categorised
- Amounts verified against OCR
- Archive backed up

## Limits

- Tax authorities set retention periods
- Keep originals where required
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
