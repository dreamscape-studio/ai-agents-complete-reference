# Accountant Month-End Close Checklist

**Category:** Professions

## Purpose

Close the month without missing reconciliations or accruals.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a month-end close checklist for [BUSINESS_TYPE] using [ACCOUNTING_SYSTEM], covering bank and card reconciliations, receivables, payables, payroll, accruals, prepayments, tax accounts, and management reports for [PERIOD]. Assign each step an owner role and a due day.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A sequenced close checklist with owner, due day, and evidence to file.

Quality checks before you finish:
- Every name, date, and number matches what was provided.
- Fact, judgement, and unknowns are clearly separated.
- The output is usable by the next person without extra explanation.

Constraints:
- Do not invent facts, results, qualifications, or regulations; flag gaps instead.
- Regulated advice (medical, legal, financial, safety) stays general until a qualified professional confirms it for the specific case.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[BUSINESS_TYPE]` | business type, with exact names, dates, and numbers where relevant |
| `[ACCOUNTING_SYSTEM]` | accounting system, with exact names, dates, and numbers where relevant |
| `[PERIOD]` | the time period covered |

## Expected output

A sequenced close checklist with owner, due day, and evidence to file.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
