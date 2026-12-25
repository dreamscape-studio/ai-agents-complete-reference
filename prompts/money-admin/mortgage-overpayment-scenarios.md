# Mortgage Overpayment Scenarios

**Category:** Money Admin

## Purpose

Model overpayments against other uses of spare cash.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Model mortgage overpayment scenarios for balance [BALANCE], rate [RATE], term remaining [TERM], spare cash [SPARE_CASH]. Estimate interest saved and term shortened with assumptions, check overpayment limits to verify with lender, and compare with keeping cash accessible. General information only.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
Overpayment scenarios with assumptions and checks.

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
| `[BALANCE]` | balance, with exact names, dates, and numbers where relevant |
| `[RATE]` | rate, with exact names, dates, and numbers where relevant |
| `[TERM]` | term, with exact names, dates, and numbers where relevant |
| `[SPARE_CASH]` | spare cash, with exact names, dates, and numbers where relevant |

## Expected output

Overpayment scenarios with assumptions and checks.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
