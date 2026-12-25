# Follow-Up After a Meeting

**Category:** Communication

## Purpose

Send a follow-up that locks in decisions and actions.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a follow-up email after a meeting about [TOPIC] with [ATTENDEES]. Decisions: [DECISIONS]. Actions with owners and dates: [ACTIONS]. Open questions: [OPEN]. Keep it scannable, thank contributors specifically, invite corrections within [CORRECTION_WINDOW], and state the next check-in. Tone: [TONE].

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
A scannable follow-up locking decisions and actions.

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
| `[TOPIC]` | meeting subject |
| `[ATTENDEES]` | participants |
| `[DECISIONS]` | what was agreed |
| `[ACTIONS]` | owned tasks |
| `[OPEN]` | unresolved items |
| `[CORRECTION_WINDOW]` | time to object |
| `[TONE]` | formal or friendly |

## Expected output

A scannable follow-up locking decisions and actions.

## Tips and variants

- Silence after a follow-up becomes agreement; say so politely.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
