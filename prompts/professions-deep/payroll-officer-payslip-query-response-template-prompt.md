# Payroll Officer Payslip Query Response Template Prompt

**Category:** Professions Deep

## Purpose

Answer payslip queries accurately and traceably.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a response structure for query about [PAY_ELEMENT] in period [PAY_PERIOD]. Show gross-to-net walk-through fields, tax code explanation limits, correction process, and escalation to HMRC-equivalent authority where relevant.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A response structure with correction steps.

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
| `[PAY_ELEMENT]` | pay element, with exact names, dates, and numbers where relevant |
| `[PAY_PERIOD]` | pay period, with exact names, dates, and numbers where relevant |

## Expected output

A response structure with correction steps.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
