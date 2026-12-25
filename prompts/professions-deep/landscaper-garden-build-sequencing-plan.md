# Landscaper Garden Build Sequencing Plan

**Category:** Professions Deep

## Purpose

Sequence a garden build so trades do not undo each other.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Sequence works for garden [GARDEN_PLAN_SUMMARY] with access [ACCESS_LIMITS]. Order groundworks, drainage, electrics, paving, planting, and irrigation, with material storage and neighbour protection steps.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A build sequence with dependencies and storage plan.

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
| `[GARDEN_PLAN_SUMMARY]` | garden plan summary, with exact names, dates, and numbers where relevant |
| `[ACCESS_LIMITS]` | access limits, with exact names, dates, and numbers where relevant |

## Expected output

A build sequence with dependencies and storage plan.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
