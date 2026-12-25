# Product Manager User Story and Acceptance Criteria

**Category:** Professions

## Purpose

Write a story engineers can build and test.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a user story for [FEATURE] for [USER_TYPE] who needs [NEED]. Add acceptance criteria in given-when-then form covering the happy path, empty states, errors, permissions, and analytics events, plus explicit out-of-scope items.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A user story with testable acceptance criteria and out-of-scope list.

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
| `[FEATURE]` | feature, with exact names, dates, and numbers where relevant |
| `[USER_TYPE]` | user type, with exact names, dates, and numbers where relevant |
| `[NEED]` | need, with exact names, dates, and numbers where relevant |

## Expected output

A user story with testable acceptance criteria and out-of-scope list.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
