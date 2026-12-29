---
name: doti-duplicate-retry-archiving-routine
description: "Duplicate Action Prevention: Archiving Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Duplicate Action Prevention: Archiving Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for archiving routine work centred on duplicate action prevention. Documented basis: retries can duplicate an external action; verify status before re-asking. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Actions where duplication is costly
- Status-check wording that never re-executes
- Confirmation evidence per action type
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Ask status only when a reply is slow
2. Check the merchant, calendar or sent folder before any retry
3. Log near-duplicates to tune your patience threshold

## Guardrails specific to this skill
- Design against: Two bookings, two sent emails or two payments from one intent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Re-issuing a consequential instruction waits until status is proven. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Status-check log showing no duplicate external actions. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Two bookings, two sent emails or two payments from one intent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Watch this for me: archiving routine work centred on duplicate action prevention. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on the evening before 21 August or when I say stop. Quiet hours always apply."

**Run.** For archiving routine work centred on duplicate action prevention, Doti works the skill in order: (1) Ask status only when a reply is slow; (2) Check the merchant, calendar or sent folder before any retry; (3) Log near-duplicates to tune your patience threshold. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (archiving routine work centred on duplicate action prevention), plus a plain statement of anything still open. That matches this skill's evidence bar: Status-check log showing no duplicate external actions. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **Two bookings, two sent emails or two payments from one intent — the named risk for duplicate action prevention: archiving routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Duplicate alerts for one change arrive on two channels and contradictory actions follow.** Recovery: One alerting channel per watch; other channels get the digest, and every alert carries the observed timestamp.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in duplicate action prevention: archiving routine, that means 'archiving routine work centred on duplicate action prevention' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Evidence for duplicate action prevention: archiving routine is present and checked at the source: Status-check log showing no duplicate external actions.
- [ ] Inputs for duplicate action prevention: archiving routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in duplicate action prevention: archiving routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Alert channels respect the same quiet hours as every other proactive message.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- Doti-specific, applied to duplicate action prevention: archiving routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For duplicate action prevention: archiving routine (archiving routine work centred on duplicate action prevention), this skill rests on documented Doti capability: texting a request the way you would text a person; Doti keeps working in the background after you put your phone down and texts back a report of what it found and did (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
