# Editor Commissioning Brief

**Category:** Professions

## Purpose

Commission a piece a writer can deliver first time.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a commissioning brief for a [PIECE_TYPE] on [TOPIC] for [AUDIENCE], length [WORD_COUNT], deadline [DEADLINE]. Cover angle, must-include points, sources to speak to, structure, tone, what to avoid, fee and rights placeholders, and how revisions will work.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A complete commissioning brief with angle, structure, and terms placeholders.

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
| `[PIECE_TYPE]` | piece type, with exact names, dates, and numbers where relevant |
| `[TOPIC]` | the subject, stated specifically |
| `[AUDIENCE]` | who will read or hear it and what they already know |
| `[WORD_COUNT]` | target length, for example 900 |
| `[DEADLINE]` | when it must be ready |

## Expected output

A complete commissioning brief with angle, structure, and terms placeholders.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
