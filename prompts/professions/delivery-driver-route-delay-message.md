# Delivery Driver Route Delay Message

**Category:** Professions

## Purpose

Tell customers about a delay before they chase you.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write delay messages for deliveries affected by [DELAY_CAUSE] on route [ROUTE_CONTEXT]. Give a short text version and a fuller email version, each with revised window [NEW_WINDOW], what the customer should do, and how to reschedule, without promising a time I cannot keep.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
Short and long delay messages with revised window and reschedule route.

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
| `[DELAY_CAUSE]` | delay cause, with exact names, dates, and numbers where relevant |
| `[ROUTE_CONTEXT]` | route context, with exact names, dates, and numbers where relevant |
| `[NEW_WINDOW]` | new window, with exact names, dates, and numbers where relevant |

## Expected output

Short and long delay messages with revised window and reschedule route.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
