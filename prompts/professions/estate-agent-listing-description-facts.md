# Estate Agent Listing Description From Facts

**Category:** Professions

## Purpose

Write a listing that sells without inventing features.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a listing description for [PROPERTY_TYPE] using only these facts: [PROPERTY_FACTS]. Lead with the strongest genuine feature, describe rooms in walking order, mention [LOCAL_HIGHLIGHTS] only as provided, and end with viewing arrangements [VIEWING_DETAILS]. Flag any fact that needs verifying before publication.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A publishable listing plus a verify-before-publishing list.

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
| `[PROPERTY_FACTS]` | property facts, with exact names, dates, and numbers where relevant |
| `[LOCAL_HIGHLIGHTS]` | local highlights, with exact names, dates, and numbers where relevant |
| `[VIEWING_DETAILS]` | viewing details, with exact names, dates, and numbers where relevant |

## Expected output

A publishable listing plus a verify-before-publishing list.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
