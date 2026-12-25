# Goal to Actions

**Category:** Productivity

## Purpose

Convert a goal into this week's behaviour.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
My goal: [GOAL] by [DATE]. Current state: [CURRENT_STATE]. Time I can give weekly: [WEEKLY_TIME]. Work backwards: milestones, weekly targets, this week's specific actions, daily minimum, how I will measure progress, and the obstacle most likely to stop me with a pre-planned response.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A backward plan from goal to daily minimum with obstacle response.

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
| `[GOAL]` | the outcome |
| `[DATE]` | target date |
| `[CURRENT_STATE]` | starting point |
| `[WEEKLY_TIME]` | hours available |

## Expected output

A backward plan from goal to daily minimum with obstacle response.

## Tips and variants

- Measure behaviour weekly and outcomes monthly; outcomes lag.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
