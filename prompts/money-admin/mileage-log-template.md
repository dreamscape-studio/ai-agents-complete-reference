# Mileage Log Template

**Category:** Money Admin

## Purpose

Keep a mileage log that satisfies employer or tax needs.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a mileage log for [DRIVER_TYPE] driving [VEHICLE] for [PURPOSE]. Include fields for date, start and end, purpose, miles, and rate placeholder, plus habits to capture trips the same day and monthly totals. Note rate and rules to verify for [COUNTRY_OR_REGION].

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A mileage log layout with capture habits.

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
| `[DRIVER_TYPE]` | driver type, with exact names, dates, and numbers where relevant |
| `[VEHICLE]` | vehicle, with exact names, dates, and numbers where relevant |
| `[PURPOSE]` | purpose, with exact names, dates, and numbers where relevant |
| `[COUNTRY_OR_REGION]` | your country or region, so rules can be checked locally |

## Expected output

A mileage log layout with capture habits.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
