# Meeting Invitation

**Category:** Communication

## Purpose

Invite people to a meeting they can prepare for.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a meeting invitation for [PURPOSE] with [ATTENDEES] on [DATE_TIME] for [DURATION], location or link [LOCATION]. Include why each person is needed, agenda with decisions expected, pre-reading, what to bring, and a note that declining with input in writing is welcome if attendance is not essential. Subject line must state purpose and decision.

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
A complete invitation with agenda and pre-reading.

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
| `[PURPOSE]` | meeting goal |
| `[ATTENDEES]` | invitees |
| `[DATE_TIME]` | when |
| `[DURATION]` | length |
| `[LOCATION]` | place or link |

## Expected output

A complete invitation with agenda and pre-reading.

## Tips and variants

- If invitees cannot tell why they are needed, they will not prepare.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
