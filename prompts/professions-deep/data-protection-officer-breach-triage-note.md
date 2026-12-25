# Data Protection Officer Breach Triage Note

**Category:** Professions Deep

## Purpose

Triage a suspected personal data breach in the first hours.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a triage note for incident [INCIDENT_DESCRIPTION] affecting data [DATA_TYPES]. Cover containment, evidence preservation, risk to individuals, notification deadlines to verify, and communication drafts needed.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A triage note with containment and notification checks.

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
| `[INCIDENT_DESCRIPTION]` | incident description, with exact names, dates, and numbers where relevant |
| `[DATA_TYPES]` | data types, with exact names, dates, and numbers where relevant |

## Expected output

A triage note with containment and notification checks.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
