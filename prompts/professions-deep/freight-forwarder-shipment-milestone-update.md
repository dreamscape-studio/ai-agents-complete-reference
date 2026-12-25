# Freight Forwarder Shipment Milestone Update

**Category:** Professions Deep

## Purpose

Update a customer on shipment milestones without jargon.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write an update for shipment [SHIPMENT_DETAILS] currently at [CURRENT_STAGE]. Cover what happened, what happens next, documents pending, charges to expect, and delay risks stated honestly.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A milestone update with next steps and charges.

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
| `[SHIPMENT_DETAILS]` | shipment details, with exact names, dates, and numbers where relevant |
| `[CURRENT_STAGE]` | current stage, with exact names, dates, and numbers where relevant |

## Expected output

A milestone update with next steps and charges.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
