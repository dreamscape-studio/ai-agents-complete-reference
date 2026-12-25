# Nurse Shift Handover Note

**Category:** Professions

## Purpose

Turn scattered ward notes into a safe, structured handover.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn these notes [SHIFT_NOTES] into a handover for [PATIENT_GROUP] covering identity checks, current condition, changes this shift, medicines or tasks due, risks, and what to escalate. Flag anything missing or contradictory instead of smoothing it over.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A structured handover with due tasks, risks, escalation triggers, and a missing-information list.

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
| `[SHIFT_NOTES]` | shift notes, with exact names, dates, and numbers where relevant |
| `[PATIENT_GROUP]` | patient group, with exact names, dates, and numbers where relevant |

## Expected output

A structured handover with due tasks, risks, escalation triggers, and a missing-information list.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
