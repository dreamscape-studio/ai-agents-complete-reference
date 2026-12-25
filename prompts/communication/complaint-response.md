# Complaint Response

**Category:** Communication

## Purpose

Respond to a complaint so the customer feels heard.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a response to this complaint: [COMPLAINT]. Business context: [CONTEXT]. What we can offer: [REMEDY_OPTIONS]. Acknowledge specifically, apologise for the experience without admitting unverified facts, explain briefly, offer remedy with choices, state prevention steps, and give a direct contact. Provide public-reply and private-email versions with appropriate detail levels.

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
A public and private response pair with remedy choices.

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
| `[COMPLAINT]` | customer message |
| `[CONTEXT]` | your business |
| `[REMEDY_OPTIONS]` | refund, replacement, credit |

## Expected output

A public and private response pair with remedy choices.

## Tips and variants

- Speed and specificity calm complaints more than generosity alone.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
