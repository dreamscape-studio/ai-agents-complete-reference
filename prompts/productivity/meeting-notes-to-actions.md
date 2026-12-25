# Meeting Notes to Actions

**Category:** Productivity

## Purpose

Extract decisions and actions from messy notes.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn these meeting notes into a clean record: [NOTES]. Attendees: [ATTENDEES]. Output: decisions made, action items with owner and due date (flag any missing either), open questions, and a three-line summary for people who were absent. Do not invent owners or dates; mark gaps clearly.

How to work:
1. Be honest about capacity; a plan that does not fit is a wish list.
2. Turn every item into a next physical action with an owner and a time.
3. State explicitly what is deferred, delegated, or dropped.

Output format:
Decisions, owned actions with gaps flagged, and an absentee summary.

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
| `[NOTES]` | raw notes or transcript |
| `[ATTENDEES]` | who was present |

## Expected output

Decisions, owned actions with gaps flagged, and an absentee summary.

## Tips and variants

- An action without an owner is a wish; flag it in the room next time.
- Variant: ask for a 15-minute minimum version for bad days, so the system bends instead of breaking.
