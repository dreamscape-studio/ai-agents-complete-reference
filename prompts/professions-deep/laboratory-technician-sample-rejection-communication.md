# Laboratory Technician Sample Rejection Communication

**Category:** Professions Deep

## Purpose

Tell wards why samples were rejected and how to recollect.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a message about rejected samples [REJECTION_REASONS] from ward [WARD]. State criteria applied, patient safety impact of delay, recollection steps, and labelling checks to prevent repeats.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A rejection message with recollection steps.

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
| `[REJECTION_REASONS]` | rejection reasons, with exact names, dates, and numbers where relevant |
| `[WARD]` | ward, with exact names, dates, and numbers where relevant |

## Expected output

A rejection message with recollection steps.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
