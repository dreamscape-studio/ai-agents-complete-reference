# Project Task Breakdown

**Category:** Productivity

## Purpose

Break a project into next actions you can start.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Break this project into actionable tasks: [PROJECT]. Deadline: [DEADLINE]. Resources and constraints: [CONSTRAINTS]. Organise by phase, make each task start with a verb and be finishable in one sitting, mark dependencies and the critical path, flag tasks needing other people, and identify the very first physical next action.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A phased task list with dependencies, critical path, and first action.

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
| `[PROJECT]` | the goal and deliverable |
| `[DEADLINE]` | due date |
| `[CONSTRAINTS]` | people, budget, tools |

## Expected output

A phased task list with dependencies, critical path, and first action.

## Tips and variants

- If a task cannot be started today, it is still a project, not a task.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
