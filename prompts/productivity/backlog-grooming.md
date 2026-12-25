# Backlog Grooming

**Category:** Productivity

## Purpose

Clean a backlog into a short, honest priority list.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Here is my backlog: [BACKLOG]. Capacity next [PERIOD]: [CAPACITY]. Help me groom it: merge duplicates, delete or archive stale items with reasons, split epics into startable tasks, estimate sizes roughly, and produce a prioritised short list that fits capacity plus an explicit not-now list.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A groomed, capacity-fitted priority list with a not-now list.

Quality checks before you finish:
- Time estimates include buffers and transition time.
- The top priorities are few enough to remember without looking.
- There is a review point where the plan is corrected, not just followed.

Constraints:
- Protect rest and health constraints as fixed commitments, not leftover time.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[BACKLOG]` | the full task list |
| `[PERIOD]` | planning window |
| `[CAPACITY]` | time or points available |

## Expected output

A groomed, capacity-fitted priority list with a not-now list.

## Tips and variants

- A backlog everything survives in is a museum, not a plan.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
