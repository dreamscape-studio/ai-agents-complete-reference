# Underwriter Risk Information Request Letter

**Category:** Professions Deep

## Purpose

Request missing risk information before quoting cover.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a request letter for risk [RISK_DESCRIPTION] seeking cover [COVER_SOUGHT]. List construction, protection, occupancy, claims history, and survey needs, with why each item affects terms.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A request letter with reasons per item.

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
| `[RISK_DESCRIPTION]` | risk description, with exact names, dates, and numbers where relevant |
| `[COVER_SOUGHT]` | cover sought, with exact names, dates, and numbers where relevant |

## Expected output

A request letter with reasons per item.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
