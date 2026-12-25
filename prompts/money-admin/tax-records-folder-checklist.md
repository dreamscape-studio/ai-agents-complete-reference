# Tax Records Folder Checklist

**Category:** Money Admin

## Purpose

Gather tax records before the deadline rush.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a tax records checklist for [TAXPAYER_TYPE] in [COUNTRY_OR_REGION] for [TAX_YEAR], covering income documents, deductible expense evidence, property or investment records, and prior-year carryovers. Mark items to confirm with a qualified tax professional; do not state filing rules as certain.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A records checklist with professional-confirmation flags.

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
| `[TAXPAYER_TYPE]` | taxpayer type, with exact names, dates, and numbers where relevant |
| `[COUNTRY_OR_REGION]` | your country or region, so rules can be checked locally |
| `[TAX_YEAR]` | tax year, with exact names, dates, and numbers where relevant |

## Expected output

A records checklist with professional-confirmation flags.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
