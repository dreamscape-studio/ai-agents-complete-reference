# Checklist Builder

**Category:** Productivity

## Purpose

Build a checklist for a process that must not fail.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a checklist for [PROCESS] performed [FREQUENCY] by [WHO]. Failure history: [FAILURES]. Separate do-confirm items (verify after) from read-do items (follow step by step), keep it to one page in spirit, order by workflow, and mark the three items whose failure is catastrophic. Include a version and review date line.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A one-page checklist with critical items marked.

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
| `[PROCESS]` | the procedure |
| `[FREQUENCY]` | how often |
| `[WHO]` | who performs it |
| `[FAILURES]` | what has gone wrong before |

## Expected output

A one-page checklist with critical items marked.

## Tips and variants

- Checklists work when they are short enough to actually use.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
