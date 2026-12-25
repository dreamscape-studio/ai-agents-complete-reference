# Mechanic Diagnostic Explanation for an Owner

**Category:** Professions

## Purpose

Explain a car fault, options, and urgency honestly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Explain this diagnosis [DIAGNOSIS] on a [VEHICLE] to its owner: what the part does, symptoms it explains, how it was tested [TESTS], repair options and costs I provide [OPTIONS], what happens if deferred, and which items are safety-critical versus advisory.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An owner-friendly explanation with options, urgency, and safety split.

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
| `[DIAGNOSIS]` | diagnosis, with exact names, dates, and numbers where relevant |
| `[VEHICLE]` | vehicle, with exact names, dates, and numbers where relevant |
| `[TESTS]` | tests, with exact names, dates, and numbers where relevant |
| `[OPTIONS]` | options, with exact names, dates, and numbers where relevant |

## Expected output

An owner-friendly explanation with options, urgency, and safety split.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
