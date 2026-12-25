# Tailor Bespoke Suit Fitting Notes Structure

**Category:** Professions Deep

## Purpose

Record fitting observations so alterations are unambiguous.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Structure fitting notes for a suit at stage [FITTING_STAGE] for client posture [POSTURE_NOTES]. Cover balance, sleeve pitch, collar, trouser break, client preferences versus house style, and chalk-mark conventions to photograph.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A fitting record with alteration instructions.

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
| `[FITTING_STAGE]` | fitting stage, with exact names, dates, and numbers where relevant |
| `[POSTURE_NOTES]` | posture notes, with exact names, dates, and numbers where relevant |

## Expected output

A fitting record with alteration instructions.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
