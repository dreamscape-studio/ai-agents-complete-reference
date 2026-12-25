# Balanced Plate Meal Building

**Category:** Health General

## Purpose

Build balanced meals without counting everything.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Teach balanced plate building for meals [MEAL_TYPES] with dietary pattern [PATTERN] and budget [BUDGET]. Show plate proportions in words, protein, fibre, and colour variety, swaps for dislikes [DISLIKES], and label questions for packaged foods. General nutrition education, not a personal diet prescription.

How to work:
1. State that this is general information and name what a clinician would need to assess personally.
2. Explain in plain language, separating well-established guidance from uncertainty.
3. End with questions for a professional and signs that need prompt or urgent care.

Output format:
A plate-building guide with swaps.

Quality checks before you finish:
- No diagnosis, prescription, or personal risk judgement is made.
- Red-flag and seek-care signs are explicit.
- Language is calm, non-alarmist, and free of blame.

Constraints:
- General health information only; it does not replace assessment by a qualified clinician who knows the person.
- Do not diagnose, prescribe, or advise starting, stopping, or changing prescribed treatment.
- For emergency symptoms, direct the reader to emergency services immediately.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[MEAL_TYPES]` | meal types, with exact names, dates, and numbers where relevant |
| `[PATTERN]` | pattern, with exact names, dates, and numbers where relevant |
| `[BUDGET]` | money available, with currency |
| `[DISLIKES]` | dislikes, with exact names, dates, and numbers where relevant |

## Expected output

A plate-building guide with swaps.

## Tips and variants

- Take the question list to the appointment; short appointments reward preparation.
- Variant: ask for the same information as a one-page summary to share with family.
