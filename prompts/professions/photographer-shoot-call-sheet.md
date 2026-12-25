# Photographer Shoot Call Sheet

**Category:** Professions

## Purpose

Run a shoot day without forgotten kit or people.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a call sheet for a [SHOOT_TYPE] at [LOCATION] on [DATE]. Include schedule, people and roles, contact placeholders, kit list, shot list in priority order, permissions or releases needed, weather or light backup plan, and wrap-up steps.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A one-page call sheet with schedule, kit, shots, and backup plan.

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
| `[SHOOT_TYPE]` | shoot type, with exact names, dates, and numbers where relevant |
| `[LOCATION]` | where it happens |
| `[DATE]` | the date, in a clear format |

## Expected output

A one-page call sheet with schedule, kit, shots, and backup plan.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
