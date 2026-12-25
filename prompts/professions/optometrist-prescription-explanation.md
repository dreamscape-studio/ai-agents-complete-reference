# Optometrist Prescription Explanation

**Category:** Professions

## Purpose

Explain an eye prescription and lens choices in plain language.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Explain this eye prescription [PRESCRIPTION_DETAILS] to a patient described as [PATIENT_CONTEXT], in plain language. Cover what each number and abbreviation means, how the two eyes differ, lens and coating options I list [LENS_OPTIONS] with trade-offs, adaptation expectations, and symptoms that should prompt a return visit or urgent eye care. Do not change the prescription or diagnose eye disease.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A plain-language prescription explanation with lens trade-offs and return-visit signs.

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
| `[PRESCRIPTION_DETAILS]` | prescription details, with exact names, dates, and numbers where relevant |
| `[PATIENT_CONTEXT]` | patient context, with exact names, dates, and numbers where relevant |
| `[LENS_OPTIONS]` | lens options, with exact names, dates, and numbers where relevant |

## Expected output

A plain-language prescription explanation with lens trade-offs and return-visit signs.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
