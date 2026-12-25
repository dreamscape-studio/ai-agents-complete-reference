# Librarian Reading List for a Reluctant Reader

**Category:** Professions

## Purpose

Match a reluctant reader with books they might finish.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a reading list for a [AGE] reader who liked [LIKED_BOOKS_OR_MEDIA] and dislikes [DISLIKES], reading level [READING_LEVEL]. Offer short, high-hook options across formats, say in one line why each might land, and order them from easiest win to stretch.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An ordered list with format, length feel, hook, and why it fits this reader.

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
| `[AGE]` | age, with exact names, dates, and numbers where relevant |
| `[LIKED_BOOKS_OR_MEDIA]` | liked books or media, with exact names, dates, and numbers where relevant |
| `[DISLIKES]` | dislikes, with exact names, dates, and numbers where relevant |
| `[READING_LEVEL]` | for example plain language for a general reader |

## Expected output

An ordered list with format, length feel, hook, and why it fits this reader.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
