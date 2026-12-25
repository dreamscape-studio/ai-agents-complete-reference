# Videographer Client Revision Response

**Category:** Professions

## Purpose

Handle revision requests without endless free rounds.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a response to these client revision notes [REVISION_NOTES] on [VIDEO_PROJECT]. Sort notes into included revisions, new scope, and unclear requests needing a decision, estimate effort for each group, and propose a consolidated next cut with a deadline.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A client response sorting revisions by scope with effort and next cut plan.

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
| `[REVISION_NOTES]` | revision notes, with exact names, dates, and numbers where relevant |
| `[VIDEO_PROJECT]` | video project, with exact names, dates, and numbers where relevant |

## Expected output

A client response sorting revisions by scope with effort and next cut plan.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
