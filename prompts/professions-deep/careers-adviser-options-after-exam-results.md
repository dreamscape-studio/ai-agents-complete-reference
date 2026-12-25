# Careers Adviser Options After Exam Results

**Category:** Professions Deep

## Purpose

Advise a student whose results differ from predictions.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan an advice session for student [STUDENT_PROFILE] with results [RESULTS] aiming at [GOAL]. Cover remark or resit options in general terms, alternative routes, gap-year use, and decision deadlines.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A session plan with route comparisons.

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
| `[STUDENT_PROFILE]` | student profile, with exact names, dates, and numbers where relevant |
| `[RESULTS]` | results, with exact names, dates, and numbers where relevant |
| `[GOAL]` | goal, with exact names, dates, and numbers where relevant |

## Expected output

A session plan with route comparisons.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
