# Fitness Coach Client Progress Review

**Category:** Professions

## Purpose

Review progress and set the next training block.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review progress for a client training for [GOAL] using these logs [TRAINING_LOGS] and constraints [CONSTRAINTS]. Summarise what improved, what stalled and likely why, then propose the next block with progression rules and deload triggers. General coaching information; refer pain or medical issues to a clinician.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A progress review and next-block plan with progression rules.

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
| `[GOAL]` | the outcome you want |
| `[TRAINING_LOGS]` | training logs, with exact names, dates, and numbers where relevant |
| `[CONSTRAINTS]` | constraints, with exact names, dates, and numbers where relevant |

## Expected output

A progress review and next-block plan with progression rules.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
