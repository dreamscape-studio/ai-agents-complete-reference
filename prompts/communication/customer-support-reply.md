# Customer Support Reply

**Category:** Communication

## Purpose

Reply to support tickets with empathy and resolution.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a support reply to this customer message: [MESSAGE]. Product context: [CONTEXT]. Solution or status: [SOLUTION]. Acknowledge the specific issue, apologise for friction, give clear steps or honest status with timeframe, confirm what happens next, and close warmly. Provide a variant for when the answer is not what they hoped, with alternatives offered.

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
A resolution reply plus a disappointing-answer variant.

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
| `[MESSAGE]` | customer ticket |
| `[CONTEXT]` | product and policy |
| `[SOLUTION]` | fix or status |

## Expected output

A resolution reply plus a disappointing-answer variant.

## Tips and variants

- Name their exact issue back; generic empathy reads as a script.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
