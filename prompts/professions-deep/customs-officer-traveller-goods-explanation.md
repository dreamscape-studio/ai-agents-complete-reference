# Customs Officer Traveller Goods Explanation

**Category:** Professions Deep

## Purpose

Explain duty and allowance decisions clearly at the border.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write an explanation script for traveller with goods [GOODS_LIST] arriving in [COUNTRY]. Cover allowance calculation to verify, valuation evidence, payment and seizure options in general terms, and appeal information.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A script with calculation steps and appeal route.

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
| `[GOODS_LIST]` | goods list, with exact names, dates, and numbers where relevant |
| `[COUNTRY]` | country, with exact names, dates, and numbers where relevant |

## Expected output

A script with calculation steps and appeal route.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
