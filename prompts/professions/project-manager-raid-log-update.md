# Project Manager RAID Log Update

**Category:** Professions

## Purpose

Update risks, assumptions, issues, and dependencies honestly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Update a RAID log for [PROJECT] from these notes [PROJECT_NOTES]. For each item give type, description, owner, impact, next action, and review date. Promote assumptions that proved false into issues and close items only where evidence is stated.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An updated RAID table with owners, actions, and review dates.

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
| `[PROJECT]` | project, with exact names, dates, and numbers where relevant |
| `[PROJECT_NOTES]` | project notes, with exact names, dates, and numbers where relevant |

## Expected output

An updated RAID table with owners, actions, and review dates.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
