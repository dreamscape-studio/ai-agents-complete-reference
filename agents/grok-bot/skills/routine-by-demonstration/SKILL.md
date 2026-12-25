---
name: routine-by-demonstration
description: Turn a task you do by hand into a recurring routine a Bot can repeat.
---

# Teaching a routine by demonstration

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Turn a task you do by hand into a recurring routine a Bot can repeat. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

One clean manual run; example inputs and outputs; exception cases

## Procedure

1. Perform or describe the task once, slowly, naming each decision
2. Show one good output and one rejected output
3. State the schedule, the stop conditions, and what counts as an exception
4. Have the bot narrate the routine back before its first live run

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Routine description with schedule, examples, and exception rules. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

One concrete run, with invented data, of the job above — turn a task you do by hand into a recurring routine a Bot can repeat:

- **Input:** one clean manual run, example inputs and outputs, and exception cases — concretely, a week containing a fixed appointment on Friday 12 June, one movable block, and a hard stop at 17:30.
- **Run:** the run follows the steps above, beginning: perform or describe the task once, slowly, naming each decision; the step that decides quality here is: have the bot narrate the routine back before its first live run.
- **Output:** the finished result of teaching a routine by demonstration, covering the case above, with Sara Lindqvist named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Sara Lindqvist approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "state the schedule, the stop conditions, and what counts as an exception" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: one clean manual run.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Routine description with schedule, examples, and exception rules.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — one clean manual run, example inputs and outputs, and exception cases — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents background turns and routines, drawing on the shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Demonstrating only the happy path teaches the Bot to improvise on exceptions.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
