# Postal Worker Rural Round Handover Notes

**Category:** Professions Deep

## Purpose

Hand over a rural delivery round with local knowledge intact.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write handover notes for round [ROUND_AREA] covering [DELIVERY_POINTS] addresses. Include safe places agreed with residents, dogs or gates, parcel lockers, vulnerable residents to check on, and road hazards by season.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
Handover notes with resident agreements flagged.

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
| `[ROUND_AREA]` | round area, with exact names, dates, and numbers where relevant |
| `[DELIVERY_POINTS]` | delivery points, with exact names, dates, and numbers where relevant |

## Expected output

Handover notes with resident agreements flagged.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
