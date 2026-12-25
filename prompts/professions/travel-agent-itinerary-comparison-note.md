# Travel Agent Itinerary Comparison Note

**Category:** Professions

## Purpose

Compare two itineraries on what travellers actually feel.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Compare these itineraries [ITINERARY_A] and [ITINERARY_B] for travellers who care about [PRIORITIES]. Cover total travel time, layover risk, arrival time of day, baggage, change rules, and total cost including fees I provide, then recommend with the trade-off stated plainly.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A comparison table and recommendation with the key trade-off.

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
| `[ITINERARY_A]` | itinerary a, with exact names, dates, and numbers where relevant |
| `[ITINERARY_B]` | itinerary b, with exact names, dates, and numbers where relevant |
| `[PRIORITIES]` | what matters most, in order |

## Expected output

A comparison table and recommendation with the key trade-off.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
