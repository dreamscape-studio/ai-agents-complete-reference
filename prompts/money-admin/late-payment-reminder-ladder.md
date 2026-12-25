# Late Payment Reminder Ladder

**Category:** Money Admin

## Purpose

Chase late payment with escalating, professional messages.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a reminder ladder for invoice [INVOICE_DETAILS] owed by [CLIENT] now [DAYS_LATE] days late. Draft gentle, firm, and final messages, each with amount, due date, payment method, and consequence, keeping the relationship recoverable until the last step. General templates, not legal advice.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
Three escalating reminder messages.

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
| `[INVOICE_DETAILS]` | invoice details, with exact names, dates, and numbers where relevant |
| `[CLIENT]` | client, with exact names, dates, and numbers where relevant |
| `[DAYS_LATE]` | days late, with exact names, dates, and numbers where relevant |

## Expected output

Three escalating reminder messages.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
