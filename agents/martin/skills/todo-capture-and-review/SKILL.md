---
name: martin-todo-capture-and-review
description: To-Do Capture and Review with Martin, the single-user executive-assistant style agent. Use when to-dos captured across channels need one review rhythm.
---

# To-Do Capture and Review (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
To-dos captured across channels need one review rhythm.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Capture everywhere, review in one place at a fixed time
2. Ask Martin to merge duplicates and flag items with no next action
3. Date every item or put it on a someday list explicitly
4. Close items only when evidence exists

## Guardrail
An ever-growing undated list is a guilt archive, not a system.

## Evidence of done
Reviewed list with duplicates merged and dates assigned.

## Worked example

Scenario: a Thursday that must fit a 08:15 deadline, two follow-ups owed to Aisha, and one task that has slipped three times. The job is to-do capture and review. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "to-do capture and review", gathered before the request is sent
- Plus, stated up front: the fixed points that cannot move, the one outcome that makes the day count, and what may be dropped.

Request: "To-do capture and review. Constraints: the fixed points that cannot move, the one outcome that makes the day count, and what may be dropped. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Reviewed list with duplicates merged and dates assigned, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — an ever-growing undated list is a guilt archive, not a system.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The plan is a list of everything, sequenced by nothing, so the deadline item is reached last.** Recovery: require the plan to sequence by deadline and dependency, and to name what is deliberately dropped.
- **Reminders multiply until they are ignored, including the one that mattered.** Recovery: cap reminder count per item and escalate by changing channel or owner, not by repeating louder.
- **A slipped task is rescheduled unchanged for the fourth time.** Recovery: shrink it, delegate it, or kill it explicitly; a fourth identical reschedule is a decision to avoid.

## Verification checklist

- [ ] The evidence this skill promises actually exists: reviewed list with duplicates merged and dates assigned.
- [ ] The middle step was really done, not skipped: "date every item or put it on a someday list explicitly".
- [ ] Fixed points and deadlines appear in the plan at their real times.
- [ ] Every follow-up names its owner and next date.
- [ ] Dropped items are listed as dropped, not silently missing.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- A plan that contacts other people still passes the approval gate before any message is sent.
- Proactive check-ins stay inside the hours and channels you set; quiet hours are a boundary, not a suggestion.
- Personal notes captured for planning are not quoted back to other people as context.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Martin capability: to-dos, reminders and notes (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.
