# Lighthouse Keeper Lamp Maintenance Log Review

**Category:** Professions Deep

## Purpose

Turn lamp-room notes into a maintenance record a relief keeper can trust.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review these notes [MAINTENANCE_NOTES] for a lighthouse with [LAMP_TYPE]. Separate completed work, faults, spares used, weather limits on access, and overdue checks; flag any gap that affects the light characteristic.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A structured maintenance summary with overdue items and spares to order.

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
| `[MAINTENANCE_NOTES]` | maintenance notes, with exact names, dates, and numbers where relevant |
| `[LAMP_TYPE]` | lamp type, with exact names, dates, and numbers where relevant |

## Expected output

A structured maintenance summary with overdue items and spares to order.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
