# Automation Opportunities Audit

**Category:** Productivity

## Purpose

Find repetitive work worth automating, in priority order.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Audit my recurring work for automation: [RECURRING_TASKS]. Tools I already use: [TOOLS]. For each candidate: time saved estimate, automation approach (rule, template, script, integration), setup effort, risk if it misfires, and priority. Flag tasks that should be eliminated rather than automated, and anything needing human judgement kept manual.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
A prioritised automation list with eliminate-first flags.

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
| `[RECURRING_TASKS]` | tasks you repeat |
| `[TOOLS]` | software available |

## Expected output

A prioritised automation list with eliminate-first flags.

## Tips and variants

- Automating a pointless task makes it pointless faster; eliminate first.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
