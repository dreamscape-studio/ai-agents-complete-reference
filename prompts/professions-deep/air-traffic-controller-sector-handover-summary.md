# Air Traffic Controller Sector Handover Summary

**Category:** Professions Deep

## Purpose

Hand over a busy sector without losing conflicts or restrictions.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Summarise this traffic picture [TRAFFIC_NOTES] for handover of sector [SECTOR]. List active conflicts, level restrictions, weather deviations, military or restricted airspace activity, and aircraft needing special handling, in priority order.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A prioritised handover brief with watch items.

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
| `[TRAFFIC_NOTES]` | traffic notes, with exact names, dates, and numbers where relevant |
| `[SECTOR]` | sector, with exact names, dates, and numbers where relevant |

## Expected output

A prioritised handover brief with watch items.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
