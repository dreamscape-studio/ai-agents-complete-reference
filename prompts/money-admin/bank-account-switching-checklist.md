# Bank Account Switching Checklist

**Category:** Money Admin

## Purpose

Switch bank accounts without missing payments.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a switching checklist from [CURRENT_BANK] to [NEW_BANK] for account used for [USES]. Cover direct debits and standing orders inventory, salary or benefit payment updates, pending transactions, cards and digital wallets, and keeping the old account open until [CONDITION].

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A switching checklist with payment inventory.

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
| `[CURRENT_BANK]` | current bank, with exact names, dates, and numbers where relevant |
| `[NEW_BANK]` | new bank, with exact names, dates, and numbers where relevant |
| `[USES]` | uses, with exact names, dates, and numbers where relevant |
| `[CONDITION]` | condition, with exact names, dates, and numbers where relevant |

## Expected output

A switching checklist with payment inventory.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
