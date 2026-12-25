# Habit System Design

**Category:** Productivity

## Purpose

Build a habit around cues and environment, not motivation.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a habit system to help me [HABIT_GOAL]. Current routine: [ROUTINE]. Past failures: [PAST_FAILURES]. Specify the cue, the smallest version of the behaviour, environment changes that make it easy, tracking method, reward, and a recovery plan for missed days that prevents all-or-nothing collapse.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A complete habit system with cue, minimum version, and recovery plan.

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
| `[HABIT_GOAL]` | the behaviour to build |
| `[ROUTINE]` | your typical day |
| `[PAST_FAILURES]` | what derailed you before |

## Expected output

A complete habit system with cue, minimum version, and recovery plan.

## Tips and variants

- Shrink the habit until a bad day cannot break it.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
