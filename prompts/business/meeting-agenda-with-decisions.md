# Meeting Agenda With Decisions

**Category:** Business

## Purpose

Run meetings that end in decisions and owners.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create an agenda for a [DURATION] meeting about [TOPIC] with attendees [ATTENDEES]. For each item: the decision or output needed, who presents, time box, and pre-reading. End with a decision log format and a rule for parking off-topic items. Flag anything that should be an email instead.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A decision-focused agenda with time boxes and a decision log.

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
| `[DURATION]` | meeting length |
| `[TOPIC]` | purpose |
| `[ATTENDEES]` | names and roles |

## Expected output

A decision-focused agenda with time boxes and a decision log.

## Tips and variants

- If no decision is needed, cancel the meeting and send the update.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
