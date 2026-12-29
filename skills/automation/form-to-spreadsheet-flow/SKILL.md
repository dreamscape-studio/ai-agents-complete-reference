---
name: form-to-spreadsheet-flow
description: "Use when sending form submissions into a spreadsheet with notifications and validation."
license: MIT
---

# Form to Spreadsheet Flow

## When to use

Signups, orders, or requests arrive through forms.

## Inputs

- Form fields
- Spreadsheet structure
- Notification recipients
- Spam protection

## Steps

1. Validate fields at the form: required, formats, ranges
2. Append submissions with timestamps and source page
3. Notify the right person per submission type
4. Protect against spam with honeypots or CAPTCHA
5. Review the sheet weekly for duplicates and errors

## Output

Form submissions flowing to a sheet with notifications.

## Quality checks

- Submissions timestamped and complete
- Spam filtered without blocking real users
- Notifications reach owners

## Limits

- Form data is personal data
- Limit access to the sheet
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
