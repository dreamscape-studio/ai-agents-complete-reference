# Rainy Day Fund Targets

**Category:** Money Admin

## Purpose

Set emergency savings tiers that match real risks.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Set rainy-day fund tiers for household [HOUSEHOLD] with essential monthly costs [ESSENTIAL_COSTS] and job security [SECURITY_CONTEXT]. Define starter, standard, and extended targets with what each covers, where to hold it in general terms, and refill rules after use. General information, not financial advice.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
Tiered savings targets with refill rules.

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
| `[HOUSEHOLD]` | who lives there, ages, and relevant constraints |
| `[ESSENTIAL_COSTS]` | essential costs, with exact names, dates, and numbers where relevant |
| `[SECURITY_CONTEXT]` | security context, with exact names, dates, and numbers where relevant |

## Expected output

Tiered savings targets with refill rules.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
