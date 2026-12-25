# Hotel Front Desk Difficult Check-In

**Category:** Professions

## Purpose

Handle an angry arrival when the room is not ready.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write what to say and do when a guest arrives to [PROBLEM] at a [HOTEL_TYPE] and is [GUEST_STATE]. Include acknowledgement, honest timing, interim comforts, options if the wait grows, and how to log it so the next shift honours any promise made.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A front-desk script with options, timing honesty, and logging steps.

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
| `[PROBLEM]` | problem, with exact names, dates, and numbers where relevant |
| `[HOTEL_TYPE]` | hotel type, with exact names, dates, and numbers where relevant |
| `[GUEST_STATE]` | guest state, with exact names, dates, and numbers where relevant |

## Expected output

A front-desk script with options, timing honesty, and logging steps.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
