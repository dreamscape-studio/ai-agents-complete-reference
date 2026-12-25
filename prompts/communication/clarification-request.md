# Clarification Request

**Category:** Communication

## Purpose

Ask for clarification without sounding incapable.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a message asking [PERSON] to clarify [UNCLEAR_POINT] in [CONTEXT]. What I understood so far: [UNDERSTANDING]. Options I see: [OPTIONS]. Show my working, offer interpretations to choose between, state what I will do meanwhile, and give a deadline tied to the work. Versions for manager, client, and collaborator tones.

How to work:
1. Lead with the purpose; busy readers decide in the first two lines.
2. Use facts, impact, and a specific request, in that order.
3. Match tone and length to the relationship and channel.

Output format:
Clarification messages in three tones.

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
| `[PERSON]` | who to ask |
| `[UNCLEAR_POINT]` | the ambiguity |
| `[CONTEXT]` | project or task |
| `[UNDERSTANDING]` | your current reading |
| `[OPTIONS]` | possible interpretations |

## Expected output

Clarification messages in three tones.

## Tips and variants

- Offering interpretations to pick from gets faster answers than open questions.
- Variant: ask for a shorter, firmer version and a warmer version, then choose by relationship stakes.
