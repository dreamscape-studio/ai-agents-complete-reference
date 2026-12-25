# Water Treatment Operator Taste Complaint Investigation

**Category:** Professions Deep

## Purpose

Investigate taste and odour complaints methodically.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write an investigation plan for complaints [COMPLAINT_PATTERN] in zone [SUPPLY_ZONE]. Cover sampling points, chlorine residual checks in general terms, mains flushing history, and customer communication until resolved.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An investigation plan with sampling points.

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
| `[COMPLAINT_PATTERN]` | complaint pattern, with exact names, dates, and numbers where relevant |
| `[SUPPLY_ZONE]` | supply zone, with exact names, dates, and numbers where relevant |

## Expected output

An investigation plan with sampling points.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
