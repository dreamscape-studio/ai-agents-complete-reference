# Ferry Captain Fog Crossing Decision Brief

**Category:** Professions Deep

## Purpose

Brief crew and passengers when fog threatens a scheduled crossing.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a decision brief for a ferry crossing of [ROUTE] in visibility of [VISIBILITY] with [TRAFFIC_AND_TIDES]. Cover go/no-go criteria, speed and lookout changes, passenger announcements, and the point at which to turn back or anchor.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A bridge brief plus passenger announcement wording.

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
| `[ROUTE]` | route, with exact names, dates, and numbers where relevant |
| `[VISIBILITY]` | visibility, with exact names, dates, and numbers where relevant |
| `[TRAFFIC_AND_TIDES]` | traffic and tides, with exact names, dates, and numbers where relevant |

## Expected output

A bridge brief plus passenger announcement wording.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
