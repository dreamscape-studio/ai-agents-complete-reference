# Quick Decision Matrix

**Category:** Productivity

## Purpose

Decide between options with criteria you choose consciously.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Help me decide between these options: [OPTIONS]. What matters to me: [CRITERIA]. Constraints: [CONSTRAINTS]. Weight the criteria with me, score each option with brief justification, run a sensitivity check (which weight change flips the result), and end with a recommendation plus the first step to take today.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A weighted decision with sensitivity check and first step.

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
| `[OPTIONS]` | the choices |
| `[CRITERIA]` | what matters and rough importance |
| `[CONSTRAINTS]` | budget, time, non-negotiables |

## Expected output

A weighted decision with sensitivity check and first step.

## Tips and variants

- If scores tie, the criteria are missing the real deciding factor; find it.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
