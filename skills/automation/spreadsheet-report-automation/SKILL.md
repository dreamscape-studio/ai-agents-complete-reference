---
name: spreadsheet-report-automation
description: "Use when generating recurring reports from spreadsheet data without manual copying."
license: MIT
---

# Spreadsheet Report Automation

## When to use

Weekly or monthly reports repeat the same calculations.

## Inputs

- Source sheets and data owners
- Report layout
- Recipients and schedule
- Formulas or pivot needs

## Steps

1. Separate raw data, calculations, and presentation sheets
2. Build formulas or pivots that survive new rows
3. Add data validation at entry points
4. Automate export to PDF or email on schedule
5. Include a last-updated timestamp and data source note

## Output

An automated report with timestamp and source note.

## Quality checks

- New data flows through without manual fixes
- Totals cross-checked against source
- Report states its data date

## Limits

- Automated reports amplify bad source data
- Validate inputs
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
