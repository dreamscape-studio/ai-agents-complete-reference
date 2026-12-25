# Physiotherapist Home Exercise Handout

**Category:** Professions

## Purpose

Write clear home exercises a patient will actually follow.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a home exercise handout for [CONDITION_OR_GOAL] based on these clinician-chosen exercises: [EXERCISES]. For each, give starting position, movement, repetitions or time, rest, what normal effort feels like, and when to stop and contact the clinic. Keep reading level at [READING_LEVEL].

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A one-page style handout with exercise steps, dosage, and stop-and-seek-advice rules.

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
| `[CONDITION_OR_GOAL]` | condition or goal, with exact names, dates, and numbers where relevant |
| `[EXERCISES]` | exercises, with exact names, dates, and numbers where relevant |
| `[READING_LEVEL]` | for example plain language for a general reader |

## Expected output

A one-page style handout with exercise steps, dosage, and stop-and-seek-advice rules.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
