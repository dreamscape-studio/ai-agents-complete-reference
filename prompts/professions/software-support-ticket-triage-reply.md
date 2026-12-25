# Software Support Ticket Triage Reply

**Category:** Professions

## Purpose

Reply to a support ticket and gather what engineering needs.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a reply to this ticket [TICKET_TEXT] for [PRODUCT]. Acknowledge the impact, summarise my understanding, ask only the diagnostic questions that change the next step, give any safe workaround, and state what happens next and by when.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A sendable support reply with targeted questions and next steps.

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
| `[TICKET_TEXT]` | ticket text, with exact names, dates, and numbers where relevant |
| `[PRODUCT]` | product, with exact names, dates, and numbers where relevant |

## Expected output

A sendable support reply with targeted questions and next steps.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
