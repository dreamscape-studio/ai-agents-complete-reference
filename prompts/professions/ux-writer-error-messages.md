# UX Writer Error Messages

**Category:** Professions

## Purpose

Write error messages that help people recover.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write error messages for these failures in [PRODUCT]: [FAILURE_CASES]. For each, say what happened in plain words, what the user can do next, and what was saved or lost. Avoid blame, jargon, and codes unless support needs them, and keep each under [CHARACTER_LIMIT] characters.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A set of error messages with recovery action for each failure.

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
| `[PRODUCT]` | product, with exact names, dates, and numbers where relevant |
| `[FAILURE_CASES]` | failure cases, with exact names, dates, and numbers where relevant |
| `[CHARACTER_LIMIT]` | character limit, with exact names, dates, and numbers where relevant |

## Expected output

A set of error messages with recovery action for each failure.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
