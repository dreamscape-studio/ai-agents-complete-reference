# Blacksmith Forge Safety And Stock Plan

**Category:** Professions Deep

## Purpose

Plan a forging session with stock, heats, and safety sequenced.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan a session to make [ITEMS] from stock [STOCK_AVAILABLE]. Cover cut list, heat order, tong and hardy choices, quench decisions by steel type in general terms, and forge-area safety checks.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A session plan with cut list and heat sequence.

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
| `[ITEMS]` | items, with exact names, dates, and numbers where relevant |
| `[STOCK_AVAILABLE]` | stock available, with exact names, dates, and numbers where relevant |

## Expected output

A session plan with cut list and heat sequence.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
