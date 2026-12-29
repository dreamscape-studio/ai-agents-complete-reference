---
name: timesheet-automation
description: "Use when collecting timesheets with reminders, validation, and payroll export."
license: MIT
---

# Timesheet Automation

## When to use

Hours are chased manually every period.

## Inputs

- Staff and projects
- Pay periods
- Overtime rules
- Payroll system format

## Steps

1. Pre-fill schedules so staff confirm rather than re-enter
2. Remind before deadline with escalating nudges
3. Validate totals, breaks, and overtime rules
4. Route manager approval with exception highlights
5. Export to payroll and archive approved sheets

## Output

Timesheet flow with validation and payroll export.

## Quality checks

- Late submissions near zero
- Overtime calculated by stated rules
- Payroll export matches approved hours

## Limits

- Working-time law governs breaks and overtime
- Encode current rules
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
