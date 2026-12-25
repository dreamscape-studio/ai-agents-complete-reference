# Fraud Alert Response Steps

**Category:** Money Admin

## Purpose

Respond fast and correctly to suspected bank fraud.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Give response steps for suspected fraud described as [FRAUD_SIGNS] on account [ACCOUNT_TYPE]. Order actions: contact bank via official number, freeze or dispute, change credentials from a clean device, document timeline, and monitor credit where relevant. Warn against numbers or links in suspicious messages.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
Ordered fraud response steps with warnings.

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
| `[FRAUD_SIGNS]` | fraud signs, with exact names, dates, and numbers where relevant |
| `[ACCOUNT_TYPE]` | account type, with exact names, dates, and numbers where relevant |

## Expected output

Ordered fraud response steps with warnings.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
