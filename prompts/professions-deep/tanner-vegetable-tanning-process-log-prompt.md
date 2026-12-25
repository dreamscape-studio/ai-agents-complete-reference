# Tanner Vegetable Tanning Process Log Prompt

**Category:** Professions Deep

## Purpose

Log a vegetable tanning run for repeatable leather.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a process log for hides [HIDE_TYPE] tanned with [TANNIN_SOURCE]. Cover liming, deliming, tanning liquor strengths over time, pH checks, and waste disposal responsibilities to verify locally.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A stage log with strength and pH fields.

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
| `[HIDE_TYPE]` | hide type, with exact names, dates, and numbers where relevant |
| `[TANNIN_SOURCE]` | tannin source, with exact names, dates, and numbers where relevant |

## Expected output

A stage log with strength and pH fields.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
