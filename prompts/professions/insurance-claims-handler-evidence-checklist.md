# Insurance Claims Handler Evidence Checklist

**Category:** Professions

## Purpose

Tell a claimant exactly what evidence to send.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create an evidence checklist for a [CLAIM_TYPE] claim arising from [INCIDENT]. For each item say why it is needed, acceptable formats, and what to do if it no longer exists. Add a timeline of what happens after submission and common reasons claims stall.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A claimant checklist with reasons, formats, and next-step timeline.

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
| `[CLAIM_TYPE]` | claim type, with exact names, dates, and numbers where relevant |
| `[INCIDENT]` | incident, with exact names, dates, and numbers where relevant |

## Expected output

A claimant checklist with reasons, formats, and next-step timeline.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
