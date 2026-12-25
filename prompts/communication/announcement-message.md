# Announcement Message

**Category:** Communication

## Purpose

Announce news clearly to the right people in the right order.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft an announcement about [NEWS] to [AUDIENCE] via [CHANNEL]. Key facts: [FACTS]. What changes for recipients: [IMPACT]. Action needed: [ACTION]. Include headline, lead with the news itself, context, what happens next with dates, where to ask questions, and an FAQ for predictable concerns. Note who should hear it first privately.

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
An announcement with FAQ and sequencing notes.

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
| `[NEWS]` | the announcement |
| `[AUDIENCE]` | recipients |
| `[CHANNEL]` | email, post, meeting |
| `[FACTS]` | essential details |
| `[IMPACT]` | effect on recipients |
| `[ACTION]` | what they must do |

## Expected output

An announcement with FAQ and sequencing notes.

## Tips and variants

- Lead with the news; burying it breeds rumours in the gap.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
