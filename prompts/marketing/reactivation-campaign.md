# Reactivation Campaign

**Category:** Marketing

## Purpose

Win back lapsed customers without training discount dependence.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a reactivation campaign for [BUSINESS] targeting customers inactive for [INACTIVITY_PERIOD]. Likely reasons they left: [REASONS]. Write a three-touch sequence (email or message) that acknowledges the gap, shows what changed, offers a reason to return beyond a discount, and ends with a clean goodbye option. Include suppression rules.

How to work:
1. Name the single audience and single action this piece must produce.
2. Lead with the customer's outcome, then proof, then the offer.
3. Make every claim checkable; cut superlatives that cannot be supported.

Output format:
A three-touch win-back sequence with suppression rules.

Quality checks before you finish:
- The message matches the channel and the page or step it sends people to.
- There is one call to action, repeated consistently.
- Success is defined as a measurable number before launch.

Constraints:
- Respect platform rules and advertising law: no misleading claims, fake urgency, or undisclosed sponsorship.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[BUSINESS]` | the business |
| `[INACTIVITY_PERIOD]` | how long since last activity |
| `[REASONS]` | probable churn causes |

## Expected output

A three-touch win-back sequence with suppression rules.

## Tips and variants

- A graceful goodbye improves deliverability and sometimes triggers returns.
- Variant: ask for three angles (pain, outcome, proof) and test them against each other rather than polishing one guess.
