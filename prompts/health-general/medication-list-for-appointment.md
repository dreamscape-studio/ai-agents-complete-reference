# Medication List for an Appointment

**Category:** Health General

## Purpose

Take an accurate medication list to every appointment.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a medication list from these items [MEDICINES_AND_SUPPLEMENTS] with doses and timing as I provide them. Format name, strength, frequency, reason, and prescriber, flag duplicates or unclear entries to verify, and add allergy placeholders. Do not advise changing any medicine.

How to work:
1. State that this is general information and name what a clinician would need to assess personally.
2. Explain in plain language, separating well-established guidance from uncertainty.
3. End with questions for a professional and signs that need prompt or urgent care.

Output format:
A formatted medication list with verify flags.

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
| `[MEDICINES_AND_SUPPLEMENTS]` | medicines and supplements, with exact names, dates, and numbers where relevant |

## Expected output

A formatted medication list with verify flags.

## Tips and variants

- Take the question list to the appointment; short appointments reward preparation.
- Variant: ask for the same information as a one-page summary to share with family.
