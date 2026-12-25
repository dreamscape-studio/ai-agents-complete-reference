# Polite Reminder Message

**Category:** Communication

## Purpose

Remind without nagging or apologising excessively.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write reminder messages for [WHAT] owed by [PERSON] since [WHEN]. Relationship: [RELATIONSHIP]. Provide a gentle first reminder, a firmer second with deadline, and a final notice stating consequences or next steps. Each short, specific about what is needed, and offering help if they are stuck. No passive aggression.

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
Three escalating reminders, each help-offering.

Quality checks before you finish:
- The requested action, owner, and deadline are unmistakable.
- Nothing blames character where behaviour can be described instead.
- A reader could forward it without embarrassment to either side.

Constraints:
- Do not put anything in writing that you would not want forwarded; assume messages travel.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[WHAT]` | payment, document, reply |
| `[PERSON]` | who owes it |
| `[WHEN]` | original due date |
| `[RELATIONSHIP]` | client, colleague, friend |

## Expected output

Three escalating reminders, each help-offering.

## Tips and variants

- Assume oversight first; escalation stays credible because it is gradual.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
