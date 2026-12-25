# Lawyer Client Intake Summary

**Category:** Professions

## Purpose

Capture a new matter accurately at first contact.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn this intake conversation [INTAKE_NOTES] into a summary for a [MATTER_TYPE] matter: parties, key dates, what the client wants, documents held, deadlines, conflicts to check, and questions still to ask. Do not give legal conclusions; flag issues for a qualified lawyer to assess.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An intake summary with parties, dates, documents, deadlines, and open questions.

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
| `[INTAKE_NOTES]` | intake notes, with exact names, dates, and numbers where relevant |
| `[MATTER_TYPE]` | matter type, with exact names, dates, and numbers where relevant |

## Expected output

An intake summary with parties, dates, documents, deadlines, and open questions.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
