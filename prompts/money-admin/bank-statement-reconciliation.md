# Bank Statement Reconciliation

**Category:** Money Admin

## Purpose

Reconcile statements and find what does not match.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Reconcile this statement summary [STATEMENT_ITEMS] against my records [MY_RECORDS] for [ACCOUNT_AND_PERIOD]. List matched items, unmatched items on both sides, likely duplicates or timing differences, and questions to take to the bank. Do not invent transactions to force a balance.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A reconciliation with unmatched items and bank questions.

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
| `[STATEMENT_ITEMS]` | statement items, with exact names, dates, and numbers where relevant |
| `[MY_RECORDS]` | my records, with exact names, dates, and numbers where relevant |
| `[ACCOUNT_AND_PERIOD]` | account and period, with exact names, dates, and numbers where relevant |

## Expected output

A reconciliation with unmatched items and bank questions.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
