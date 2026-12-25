# Journalist Interview Brief and Questions

**Category:** Professions

## Purpose

Prepare to interview someone who may evade answers.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Prepare an interview brief on [SUBJECT] about [TOPIC], using background I provide [BACKGROUND]. Give a one-paragraph brief, opening questions, follow-ups for likely evasions, documents to put to them, and fact-checks to run afterwards. Separate confirmed facts from allegations.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An interview brief with questions, evasion follow-ups, and fact-check list.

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
| `[SUBJECT]` | subject, with exact names, dates, and numbers where relevant |
| `[TOPIC]` | the subject, stated specifically |
| `[BACKGROUND]` | background, with exact names, dates, and numbers where relevant |

## Expected output

An interview brief with questions, evasion follow-ups, and fact-check list.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
