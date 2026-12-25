# Questions for a Doctor Appointment

**Category:** Health General

## Purpose

Prepare for a short appointment so nothing is forgotten.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Prepare me for an appointment about [CONCERN] lasting [APPOINTMENT_LENGTH]. Organise my symptoms timeline [TIMELINE], medicines, what I have tried, my top three questions, and what decision I hope to leave with. Include a one-page summary to hand over.

How to work:
1. State that this is general information and name what a clinician would need to assess personally.
2. Explain in plain language, separating well-established guidance from uncertainty.
3. End with questions for a professional and signs that need prompt or urgent care.

Output format:
An appointment brief with timeline and top questions.

Quality checks before you finish:
- No diagnosis, prescription, or personal risk judgement is made.
- Red-flag and seek-care signs are explicit.
- Language is calm, non-alarmist, and free of blame.

Constraints:
- General health information only; it does not replace assessment by a qualified clinician who knows the person.
- Do not diagnose, prescribe, or advise starting, stopping, or changing prescribed treatment.
- For emergency symptoms, direct the reader to emergency services immediately.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[CONCERN]` | concern, with exact names, dates, and numbers where relevant |
| `[APPOINTMENT_LENGTH]` | appointment length, with exact names, dates, and numbers where relevant |
| `[TIMELINE]` | timeline, with exact names, dates, and numbers where relevant |

## Expected output

An appointment brief with timeline and top questions.

## Tips and variants

- Take the question list to the appointment; short appointments reward preparation.
- Variant: ask for the same information as a one-page summary to share with family.
