# Civil Engineer Site Diary Entry

**Category:** Professions

## Purpose

Write a site diary that stands up later.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn these site notes [SITE_NOTES] into a diary entry for [DATE] on [PROJECT]: weather, labour and plant, work completed by location, materials delivered, instructions given, delays and causes, safety observations, and visitors. Keep opinion separate from fact.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A factual site diary entry with delays, instructions, and safety notes.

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
| `[SITE_NOTES]` | site notes, with exact names, dates, and numbers where relevant |
| `[DATE]` | the date, in a clear format |
| `[PROJECT]` | project, with exact names, dates, and numbers where relevant |

## Expected output

A factual site diary entry with delays, instructions, and safety notes.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
