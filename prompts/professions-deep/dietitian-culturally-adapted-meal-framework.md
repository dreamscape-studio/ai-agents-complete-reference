# Dietitian Culturally Adapted Meal Framework

**Category:** Professions Deep

## Purpose

Adapt dietary guidance to the foods a family actually eats.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a meal framework for condition [CONDITION_GENERAL] within cuisine [CUISINE] and budget [BUDGET]. Keep staple dishes, adjust portions and cooking methods, and list questions for the clinician about medication interactions.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A culturally grounded framework with clinician questions.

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
| `[CONDITION_GENERAL]` | condition general, with exact names, dates, and numbers where relevant |
| `[CUISINE]` | cuisine, with exact names, dates, and numbers where relevant |
| `[BUDGET]` | budget, with exact names, dates, and numbers where relevant |

## Expected output

A culturally grounded framework with clinician questions.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
