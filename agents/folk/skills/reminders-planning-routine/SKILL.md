---
name: folk-reminders-planning-routine
description: "Reminders and Routines: Planning Routine for Folk, grounded in documented capabilities checked 2026-12-25."
---

# Reminders and Routines: Planning Routine

[Folk overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for planning routine work centred on reminders and routines. Documented basis: reminders and scheduled routines are documented. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Reminder types worth interrupting you
- Timezone and travel handling
- Completion confirmation habit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Set reminders with explicit timezone
2. Test one across a timezone change
3. Review missed or duplicate reminders weekly

## Guardrails specific to this skill
- Design against: Reminders firing in the wrong timezone while travelling.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Reminders that message other people need your approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Reminder log with on-time rate. Check it against the source system, not against Folk's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Reminders firing in the wrong timezone while travelling.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.


## Worked example

**Input.** You message Folk: "Watch this for me: planning routine work centred on reminders and routines. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on the evening before 22 August or when I say stop. Quiet hours always apply."

**Run.** For planning routine work centred on reminders and routines, Folk works the skill in order: (1) Set reminders with explicit timezone; (2) Test one across a timezone change; (3) Review missed or duplicate reminders weekly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (planning routine work centred on reminders and routines), plus a plain statement of anything still open. That matches this skill's evidence bar: Reminder log with on-time rate. Check it against the source system, not against Folk's own summary of itself.

## Failure modes and recovery

- **Reminders firing in the wrong timezone while travelling — the named risk for reminders and routines: planning routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in reminders and routines: planning routine, that means 'planning routine work centred on reminders and routines' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Evidence for reminders and routines: planning routine is present and checked at the source: Reminder log with on-time rate.
- [ ] Inputs for reminders and routines: planning routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in reminders and routines: planning routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Folk-specific, applied to reminders and routines: planning routine: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For reminders and routines: planning routine (planning routine work centred on reminders and routines), this skill rests on documented Folk capability: messaging-native contact in the iOS app, on the web, or over iMessage, Telegram or WhatsApp, where characters and routines can text you first (good-morning messages, check-ins, reminders) and do not text at night per the FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
