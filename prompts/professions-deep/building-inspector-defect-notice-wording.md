# Building Inspector Defect Notice Wording

**Category:** Professions Deep

## Purpose

Word a defect notice that is specific, fair, and enforceable.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a notice for defects [DEFECT_LIST] at property [PROPERTY_TYPE]. For each defect give location, observed condition, standard or requirement to verify, remedy expected, and reinspection arrangement.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A defect-by-defect notice with remedy expectations.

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
| `[DEFECT_LIST]` | defect list, with exact names, dates, and numbers where relevant |
| `[PROPERTY_TYPE]` | property type, with exact names, dates, and numbers where relevant |

## Expected output

A defect-by-defect notice with remedy expectations.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
