# Calendar Audit

**Category:** Productivity

## Purpose

Audit a calendar against stated priorities.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Audit my calendar for [PERIOD]: [CALENDAR_SUMMARY]. My stated priorities: [PRIORITIES]. Calculate time by category, compare with priorities, find meeting overload, fragmentation, and missing recovery, then propose specific changes: meetings to decline, shorten, or make async, and blocks to protect. Estimate hours reclaimed.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
Time-by-category analysis with concrete reclaim proposals.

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
| `[PERIOD]` | week or month |
| `[CALENDAR_SUMMARY]` | events with durations |
| `[PRIORITIES]` | what you claim matters |

## Expected output

Time-by-category analysis with concrete reclaim proposals.

## Tips and variants

- Your calendar is your real priority list; compare it with the stated one.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
