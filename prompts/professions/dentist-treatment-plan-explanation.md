# Dentist Treatment Plan Explanation

**Category:** Professions

## Purpose

Explain dental options clearly without overstating certainty.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Explain [TREATMENT_OPTIONS] to a patient whose situation is [PATIENT_CONTEXT], using only the findings I provide: [FINDINGS]. Compare visits, likely discomfort, durability, maintenance, and costs I state, in plain language, and end with questions that check understanding.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A plain-language comparison of the options, a recommendation framed as a discussion point, and teach-back questions.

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
| `[TREATMENT_OPTIONS]` | treatment options, with exact names, dates, and numbers where relevant |
| `[PATIENT_CONTEXT]` | patient context, with exact names, dates, and numbers where relevant |
| `[FINDINGS]` | findings, with exact names, dates, and numbers where relevant |

## Expected output

A plain-language comparison of the options, a recommendation framed as a discussion point, and teach-back questions.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
