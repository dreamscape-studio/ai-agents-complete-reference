# Difficult Email

**Category:** Communication

## Purpose

Write an email that is firm, clear, and relationship-safe.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write an email about [ISSUE] to [RECIPIENT]. Facts: [FACTS]. What I need: [REQUEST]. Relationship context: [RELATIONSHIP]. Tone: firm and professional. Structure: neutral subject, brief context, facts without blame, impact, specific request with deadline, and a constructive close. Provide a shorter, firmer variant if the first is ignored.

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
A sendable email plus an escalation variant.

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
| `[ISSUE]` | the problem |
| `[RECIPIENT]` | who receives it |
| `[FACTS]` | observable events |
| `[REQUEST]` | what you need |
| `[RELATIONSHIP]` | history and stakes |

## Expected output

A sendable email plus an escalation variant.

## Tips and variants

- Facts, impact, request: the order keeps defensiveness low.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
