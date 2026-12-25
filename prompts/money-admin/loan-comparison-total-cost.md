# Loan Comparison Total Cost

**Category:** Money Admin

## Purpose

Compare loans by total cost, not monthly payment alone.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Compare loan offers [OFFERS] for borrowing [AMOUNT] over [TERM]. Calculate total repayable, fees, early repayment terms, and rate type risks from details provided, then recommend questions to ask lenders before signing. General comparison, not a borrowing recommendation.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A total-cost comparison with lender questions.

Quality checks before you finish:
- Totals add up and match the figures provided.
- Assumptions, fees, and exclusions are stated, not hidden.
- The next action and its date are unambiguous.

Constraints:
- Do not invent rates, rules, prices, or entitlements; flag them to verify from official sources.
- General information and organisation only; personal financial, tax, or legal advice needs a qualified professional.
- Never ask for passwords, full card numbers, or account credentials.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[OFFERS]` | offers, with exact names, dates, and numbers where relevant |
| `[AMOUNT]` | amount, with exact names, dates, and numbers where relevant |
| `[TERM]` | term, with exact names, dates, and numbers where relevant |

## Expected output

A total-cost comparison with lender questions.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
