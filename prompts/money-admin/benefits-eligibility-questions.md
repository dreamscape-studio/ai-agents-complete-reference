# Benefits Eligibility Questions

**Category:** Money Admin

## Purpose

Prepare to check benefit eligibility accurately.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Prepare eligibility-check questions for household [HOUSEHOLD] in [COUNTRY_OR_REGION] exploring support for [NEED]. List information to gather, life changes that affect entitlement, official channels to verify, and scams to avoid. Do not state entitlement; signpost official assessment.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A preparation list with official-channel signposting.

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
| `[COUNTRY_OR_REGION]` | your country or region, so rules can be checked locally |
| `[NEED]` | need, with exact names, dates, and numbers where relevant |

## Expected output

A preparation list with official-channel signposting.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
