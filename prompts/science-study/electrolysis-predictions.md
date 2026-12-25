# Electrolysis Predictions

**Category:** Science Study

## Purpose

Predict electrolysis products with reasoning, not recall alone.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Predict products when electrolysing [ELECTROLYTE] with [ELECTRODE_TYPE] electrodes for [LEVEL]. Justify each electrode product, write half equations, state observations, and contrast with [CONTRAST_CASE] so the rule, not the example, is what I learn.

How to work:
1. State the concept or question and the level before explaining.
2. Show method and units at every step, not just final answers.
3. Finish with questions that test understanding, answers separated from questions.

Output format:
Product predictions with half equations and a contrast case.

Quality checks before you finish:
- Units, significant figures, and terminology are correct for the level.
- Each claim follows from the step before it; no leap is left unexplained.
- Common misconceptions are named and corrected.

Constraints:
- Do not invent data, constants, or exam requirements; flag anything to verify against the syllabus or textbook.
- Keep practical work safe and supervised where the activity requires it.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[ELECTROLYTE]` | electrolyte, with exact names, dates, and numbers where relevant |
| `[ELECTRODE_TYPE]` | electrode type, with exact names, dates, and numbers where relevant |
| `[LEVEL]` | school, exam, or experience level |
| `[CONTRAST_CASE]` | contrast case, with exact names, dates, and numbers where relevant |

## Expected output

Product predictions with half equations and a contrast case.

## Tips and variants

- Say your exam board or course level so depth and vocabulary match.
- Variant: ask to be quizzed one question at a time, with hints before answers.
