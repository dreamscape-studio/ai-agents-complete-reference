---
name: exit-export-drill
description: "Exit Export Drill skill."
---

# Exit and Export Drill

[Rene overview](../../README.md) | [Skills](../README.md)

Rehearse leaving: export open tasks, routines, and confirmations, revoke connections, and confirm nothing important lives only inside Rene.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## When to use it

Use this for the following job: Rehearse leaving: export open tasks, routines, and confirmations, revoke connections, and confirm nothing important lives only inside Rene. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Calendar:** date window, timezone, minimum gap and buffers.
- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. Read availability with buffers applied, not raw gaps
2. Label every time with its timezone
3. Flag tentative and recurring items separately
4. Offer concrete slots rather than open-ended availability
5. Tie the reminder to preparation or departure, not the event start
6. Write wording that names the next physical action
7. Cap the chain at two nudges plus a summary
8. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Quoting free time that vanishes once travel and transition buffers are added.
- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

Concrete slots with timezone labels and buffer assumptions stated. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Exit and Export Drill: Rehearse leaving: export open tasks, routines, and confirmations, revoke connections, and confirm nothing important lives only inside Rene. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): reviewing who and what can reach a shared workspace before a new collaborator joins. The job: Rehearse leaving: export open tasks, routines, and confirmations, revoke connections, and confirm nothing important lives only inside Rene.

- **Input — Date window:** every Monday 09:00, plus a manual run on request.
- **Input — Timezone:** Europe/London, with all times restated in that zone.
- **Input — Minimum gap and buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Trigger time:** weekdays at 08:30, silent at weekends.

Run: Rene works the method in order — read availability with buffers applied, not raw gaps; then label every time with its timezone; then flag tentative and recurring items separately. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): concrete slots with timezone labels and buffer assumptions stated. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read availability with buffers applied, not raw gaps" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of exit and export drill.
- **Failure:** Quoting free time that vanishes once travel and transition buffers are added. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for exit and export drill, against date window.
- **Failure:** A dormant connection or old session stays live after the work it was for has ended. **Recovery:** keep a register of connections with dates, and revoke anything unused at each review; here that means pausing exit and export drill and confirming date window with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: concrete slots with timezone labels and buffer assumptions stated.
- [ ] Inputs actually used were the ones named (date window; timezone; minimum gap and buffers) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for exit and export drill, against date window).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for exit and export drill, against date window).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in exit and export drill are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using — in exit and export drill this protects concrete slots with timezone labels and buffer assumptions stated.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Skill-specific boundary for exit and export drill: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
