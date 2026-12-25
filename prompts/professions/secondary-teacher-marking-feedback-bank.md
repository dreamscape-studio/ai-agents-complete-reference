# Secondary Teacher Marking Feedback Bank

**Category:** Professions

## Purpose

Create reusable, specific feedback comments for marking.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a feedback bank for [SUBJECT_AND_LEVEL] work on [TOPIC], based on these common errors: [COMMON_ERRORS]. For each error give a short comment naming the issue, a fix-it task the student can do in five minutes, and a praise comment for when it is done well.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A table of error, comment, fix-it task, and praise wording.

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
| `[SUBJECT_AND_LEVEL]` | subject and level, with exact names, dates, and numbers where relevant |
| `[TOPIC]` | the subject, stated specifically |
| `[COMMON_ERRORS]` | common errors, with exact names, dates, and numbers where relevant |

## Expected output

A table of error, comment, fix-it task, and praise wording.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
