# Farmer Crop Observation Log

**Category:** Professions

## Purpose

Record field observations that guide the next decision.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn these field notes [FIELD_NOTES] for [CROP] in [FIELD_CONTEXT] into an observation log: growth stage, soil and moisture, pest or disease signs, weather since last visit, actions taken, and what to check next visit. Flag anything needing an agronomist rather than guessing a diagnosis.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A structured field log with next-visit checks and escalation flags.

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
| `[FIELD_NOTES]` | field notes, with exact names, dates, and numbers where relevant |
| `[CROP]` | crop, with exact names, dates, and numbers where relevant |
| `[FIELD_CONTEXT]` | field context, with exact names, dates, and numbers where relevant |

## Expected output

A structured field log with next-visit checks and escalation flags.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
