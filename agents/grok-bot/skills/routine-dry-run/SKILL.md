---
name: routine-dry-run
description: Prove a new routine on copies before it touches real recipients or money.
---

# Routine dry runs

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Prove a new routine on copies before it touches real recipients or money. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Routine description; sample data; expected output

## Procedure

1. Run the routine in draft-only mode
2. Compare output field by field with your manual result
3. Inject one exception (missing file, changed price, no reply) and watch the fallback
4. Only then enable sending or spending, still behind approval

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Dry-run report with differences and exception behaviour. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

One concrete run, with invented data, of the job above — prove a new routine on copies before it touches real recipients or money:

- **Input:** routine description, sample data, and expected output — concretely, a week containing a fixed appointment on Thursday 21 May, one movable block, and a hard stop at 18:00.
- **Run:** the run follows the steps above, beginning: run the routine in draft-only mode; the step that decides quality here is: inject one exception (missing file, changed price, no reply) and watch the fallback.
- **Output:** the finished result of routine dry runs, covering the case above, with David Chen named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** David Chen approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "inject one exception (missing file, changed price, no reply) and watch the fallback" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: routine description.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Dry-run report with differences and exception behaviour.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — routine description, sample data, and expected output — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents background turns and routines, drawing on the shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

A routine that runs while devices are closed can repeat an error many times before you look.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
