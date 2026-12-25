---
name: meeting-notes-action-extraction
description: "Meeting Notes Action Extraction skill."
---

# Meeting Notes Action Extraction

[Rene overview](../../README.md) | [Skills](../README.md)

Extract owners, deadlines, and follow-ups from meeting notes into reminders, flagging anything ambiguous instead of assigning it silently.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## When to use it

Use this for the following job: Extract owners, deadlines, and follow-ups from meeting notes into reminders, flagging anything ambiguous instead of assigning it silently. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Follow-Up:** who owes what, when it was promised, tone and stop rule.
- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. State the outstanding item in one sentence
2. Draft the chase with a specific, easy next step
3. Set the stop rule: reply, refusal, or second chase
4. Hold every draft for approval before sending
5. Tie the reminder to preparation or departure, not the event start
6. Write wording that names the next physical action
7. Cap the chain at two nudges plus a summary
8. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Chasing on a schedule after the other side has already replied in another thread.
- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The draft, its send window, and the stop rule in writing. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Meeting Notes Action Extraction: Extract owners, deadlines, and follow-ups from meeting notes into reminders, flagging anything ambiguous instead of assigning it silently. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Extract owners, deadlines, and follow-ups from meeting notes into reminders, flagging anything ambiguous instead of assigning it silently.

- **Input — Who owes what:** the current, dated version from Alder & Co., not last month's copy.
- **Input — When it was promised:** the current, dated version from Fernwood Clinic, not last month's copy.
- **Input — Tone and stop rule:** short bullet list, plain language, no jargon, decisions first.
- **Input — Trigger time:** the next 14 days only, then review.

Run: Rene works the method in order — state the outstanding item in one sentence; then draft the chase with a specific, easy next step; then set the stop rule: reply, refusal, or second chase. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the draft, its send window, and the stop rule in writing. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft the chase with a specific, easy next step" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of meeting notes action extraction.
- **Failure:** Chasing on a schedule after the other side has already replied in another thread. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for meeting notes action extraction, against who owes what.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in meeting notes action extraction specifically, compare the result with the evidence expected (the draft, its send window, and the stop rule in writing) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the draft, its send window, and the stop rule in writing.
- [ ] Inputs actually used were the ones named (who owes what; when it was promised; tone and stop rule) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for meeting notes action extraction, against who owes what).
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for meeting notes action extraction, against who owes what).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in meeting notes action extraction are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in meeting notes action extraction this protects the draft, its send window, and the stop rule in writing.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for meeting notes action extraction: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents calendar availability checks and adding agreed plans; [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
