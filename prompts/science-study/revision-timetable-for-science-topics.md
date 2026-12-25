# Revision Timetable for Science Topics

**Category:** Science Study

## Purpose

Plan science revision around weak topics and exam dates.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a revision timetable for [SUBJECTS] with exams on [EXAM_DATES], available time [AVAILABLE_TIME], and weak topics [WEAK_TOPICS]. Use spaced retrieval and past-paper practice, protect rest days, and show what to drop if a week goes wrong.

How to work:
1. State the concept or question and the level before explaining.
2. Show method and units at every step, not just final answers.
3. Finish with questions that test understanding, answers separated from questions.

Output format:
A spaced revision timetable with a fallback version.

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
| `[SUBJECTS]` | subjects, with exact names, dates, and numbers where relevant |
| `[EXAM_DATES]` | exam dates, with exact names, dates, and numbers where relevant |
| `[AVAILABLE_TIME]` | available time, with exact names, dates, and numbers where relevant |
| `[WEAK_TOPICS]` | weak topics, with exact names, dates, and numbers where relevant |

## Expected output

A spaced revision timetable with a fallback version.

## Tips and variants

- Say your exam board or course level so depth and vocabulary match.
- Variant: ask to be quizzed one question at a time, with hints before answers.
