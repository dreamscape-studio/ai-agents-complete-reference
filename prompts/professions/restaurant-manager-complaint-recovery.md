# Restaurant Manager Complaint Recovery

**Category:** Professions

## Purpose

Recover a bad dining experience in the moment.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Give me a recovery plan for this complaint [COMPLAINT] during service at [RESTAURANT_TYPE]. Include what to say at the table, what to offer and what not to offer, how to involve the kitchen, and a follow-up step after the visit that rebuilds trust.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A table-side script, offer guidance, kitchen steps, and follow-up.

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
| `[COMPLAINT]` | complaint, with exact names, dates, and numbers where relevant |
| `[RESTAURANT_TYPE]` | restaurant type, with exact names, dates, and numbers where relevant |

## Expected output

A table-side script, offer guidance, kitchen steps, and follow-up.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
