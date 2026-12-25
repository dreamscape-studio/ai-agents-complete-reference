# Veterinarian Discharge Instructions

**Category:** Professions

## Purpose

Send a pet home with instructions the owner can follow tonight.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write discharge instructions for a [SPECIES_AND_AGE] treated for [TREATMENT], covering medicines [MEDICINES], feeding, activity limits, wound or symptom checks, follow-up timing, and signs that mean call the clinic or an emergency vet now.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
Owner-ready discharge instructions with a daily care list and emergency signs.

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
| `[SPECIES_AND_AGE]` | species and age, with exact names, dates, and numbers where relevant |
| `[TREATMENT]` | treatment, with exact names, dates, and numbers where relevant |
| `[MEDICINES]` | medicines, with exact names, dates, and numbers where relevant |

## Expected output

Owner-ready discharge instructions with a daily care list and emergency signs.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
