# Mortgage Adviser Affordability Questions

**Category:** Professions

## Purpose

Prepare the questions an affordability assessment must answer.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
List affordability questions for a borrower in this situation [BORROWER_CONTEXT] seeking [LOAN_GOAL]. Cover income stability, committed spending, debts, dependants, rate-rise stress, and future changes, and note which answers need documentary evidence. General preparation only, not a lending decision.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A question set grouped by income, spending, debts, and stress tests.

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
| `[BORROWER_CONTEXT]` | borrower context, with exact names, dates, and numbers where relevant |
| `[LOAN_GOAL]` | loan goal, with exact names, dates, and numbers where relevant |

## Expected output

A question set grouped by income, spending, debts, and stress tests.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
