# Electrician Fault Report for a Customer

**Category:** Professions

## Purpose

Explain an electrical fault and options in plain terms.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a customer report for a fault found at [PROPERTY_TYPE]: symptoms [SYMPTOMS], tests done [TESTS], findings [FINDINGS]. Explain the likely cause, safety implications, repair options with pros and cons, and what must not be used until fixed. Do not invent test results.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A plain-language fault report with safety warnings and repair options.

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
| `[PROPERTY_TYPE]` | property type, with exact names, dates, and numbers where relevant |
| `[SYMPTOMS]` | symptoms, with exact names, dates, and numbers where relevant |
| `[TESTS]` | tests, with exact names, dates, and numbers where relevant |
| `[FINDINGS]` | findings, with exact names, dates, and numbers where relevant |

## Expected output

A plain-language fault report with safety warnings and repair options.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
