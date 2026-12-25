# SOP Writer

**Category:** Business

## Purpose

Turn a repeated task into a procedure anyone can follow.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a standard operating procedure for [TASK] performed by [ROLE] using [TOOLS]. Include purpose, when it runs, inputs needed, numbered steps with the expected result of each, common errors and fixes, quality checks, and when to escalate instead of improvising. Write so a competent newcomer succeeds first time.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A newcomer-proof SOP with checks and escalation rules.

Quality checks before you finish:
- Costs include the owner's time and salary where relevant.
- Recommendations name the condition that would change them.
- Nothing depends on a single optimistic assumption.

Constraints:
- Flag anything needing a qualified professional (legal, tax, accounting) instead of presenting it as settled.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[TASK]` | the repeated process |
| `[ROLE]` | who performs it |
| `[TOOLS]` | systems and materials used |

## Expected output

A newcomer-proof SOP with checks and escalation rules.

## Tips and variants

- Test it by handing it to someone who has never done the task.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
