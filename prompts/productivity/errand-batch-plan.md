# Errand Batching Plan

**Category:** Productivity

## Purpose

Batch errands into one efficient route.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Here are my errands: [ERRANDS]. Starting from [START], transport [TRANSPORT], time available [TIME]. Group them geographically and by type, order the stops to minimise backtracking, note opening hours or appointment constraints to check, list what to bring for each stop, and identify errands to drop, delegate, or do online instead.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
An ordered route with bring-list and drop-or-delegate flags.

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
| `[ERRANDS]` | the errand list |
| `[START]` | starting location |
| `[TRANSPORT]` | car, transit, walking |
| `[TIME]` | window available |

## Expected output

An ordered route with bring-list and drop-or-delegate flags.

## Tips and variants

- Check opening hours before leaving; one closed shop breaks the chain.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
