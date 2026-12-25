# Childcare Worker Observation Record

**Category:** Professions

## Purpose

Record a child's play as evidence of development.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn these play notes [PLAY_NOTES] for a child aged [AGE] into an observation record: what happened in sequence, skills and interests shown, language used, social interaction, and next-step activities to offer. Keep interpretation separate from observed behaviour.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An observation record with next-step activities.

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
| `[PLAY_NOTES]` | play notes, with exact names, dates, and numbers where relevant |
| `[AGE]` | age, with exact names, dates, and numbers where relevant |

## Expected output

An observation record with next-step activities.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
