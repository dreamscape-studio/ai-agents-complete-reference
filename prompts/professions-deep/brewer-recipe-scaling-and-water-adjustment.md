# Brewer Recipe Scaling And Water Adjustment

**Category:** Professions Deep

## Purpose

Scale a recipe and adjust water profile for a new brewhouse.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Scale this recipe [RECIPE] from [ORIGINAL_SIZE] to [NEW_SIZE]. Show grain, hop, and yeast scaling, efficiency assumptions, and water salt adjustments to match the target profile, flagging where linear scaling misleads.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A scaled recipe with assumptions and water additions.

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
| `[RECIPE]` | recipe, with exact names, dates, and numbers where relevant |
| `[ORIGINAL_SIZE]` | original size, with exact names, dates, and numbers where relevant |
| `[NEW_SIZE]` | new size, with exact names, dates, and numbers where relevant |

## Expected output

A scaled recipe with assumptions and water additions.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
