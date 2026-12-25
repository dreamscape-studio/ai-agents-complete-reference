# Asbestos Surveyor Management Plan Summary

**Category:** Professions Deep

## Purpose

Summarise an asbestos management plan for building users.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Summarise survey findings [FINDINGS] for building [BUILDING_TYPE]. Cover locations in plain terms, condition, do-not-disturb rules, contractor permit process, and reinspection schedule.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A user summary with permit process.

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
| `[FINDINGS]` | findings, with exact names, dates, and numbers where relevant |
| `[BUILDING_TYPE]` | building type, with exact names, dates, and numbers where relevant |

## Expected output

A user summary with permit process.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
