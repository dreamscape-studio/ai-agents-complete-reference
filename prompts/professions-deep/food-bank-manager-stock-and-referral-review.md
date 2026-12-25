# Food Bank Manager Stock And Referral Review

**Category:** Professions Deep

## Purpose

Balance stock, referrals, and dignity in a food bank.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review operations for food bank [OPERATION_SUMMARY] with referral agencies [AGENCIES]. Cover stock rotation, dietary and cultural range, parcel contents by household size, and signposting beyond food.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An operations review with parcel standards.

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
| `[OPERATION_SUMMARY]` | operation summary, with exact names, dates, and numbers where relevant |
| `[AGENCIES]` | agencies, with exact names, dates, and numbers where relevant |

## Expected output

An operations review with parcel standards.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
