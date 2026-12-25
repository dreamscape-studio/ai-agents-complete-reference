# Prioritised Daily Plan

**Category:** Productivity

## Purpose

Turn a task dump into a realistic day.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Here is everything on my mind today: [TASK_DUMP]. My fixed commitments: [COMMITMENTS]. Working hours: [HOURS]. Build a plan: top three outcomes, tasks in order with time estimates, what to defer or drop and why, buffer for interruptions, and a shutdown check. Be honest about capacity; do not schedule more than fits.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A realistic day plan with top three, order, deferrals, and buffer.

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
| `[TASK_DUMP]` | all tasks and worries |
| `[COMMITMENTS]` | meetings and fixed times |
| `[HOURS]` | available working time |

## Expected output

A realistic day plan with top three, order, deferrals, and buffer.

## Tips and variants

- Capacity honesty is the whole value; resist squeezing everything in.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
