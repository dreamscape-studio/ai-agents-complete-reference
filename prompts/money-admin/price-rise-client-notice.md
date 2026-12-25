# Price Rise Client Notice

**Category:** Money Admin

## Purpose

Announce a price rise clients can accept.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a price-rise notice for [SERVICE] moving from [OLD_PRICE] to [NEW_PRICE] from [EFFECTIVE_DATE] for clients [CLIENT_TYPE]. Explain reasons honestly without over-apologising, honour existing bookings as I specify [EXISTING_BOOKINGS], and give options for clients who cannot continue.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A sendable price-rise notice with transition options.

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
| `[SERVICE]` | service, with exact names, dates, and numbers where relevant |
| `[OLD_PRICE]` | old price, with exact names, dates, and numbers where relevant |
| `[NEW_PRICE]` | new price, with exact names, dates, and numbers where relevant |
| `[EFFECTIVE_DATE]` | effective date, with exact names, dates, and numbers where relevant |
| `[CLIENT_TYPE]` | client type, with exact names, dates, and numbers where relevant |
| `[EXISTING_BOOKINGS]` | existing bookings, with exact names, dates, and numbers where relevant |

## Expected output

A sendable price-rise notice with transition options.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
