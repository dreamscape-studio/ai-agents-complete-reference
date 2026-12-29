---
name: doti-ios-app-planning-routine
description: "Optional iOS App: Planning Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Optional iOS App: Planning Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for planning routine work centred on optional ios app. Documented basis: the iOS app adds voice messages, search, reactions and VoiceOver, iOS 18+. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- iOS version and account status
- Voice versus text for your common requests
- Notification and draft-retry settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Test voice input on one real request and check transcription
2. Search loaded history for a known decision
3. Compare app versus texting for approvals

## Guardrails specific to this skill
- Design against: A voice mishearing turning into a wrong instruction.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Voice requests for consequential actions get a text confirmation first. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Transcription accuracy note plus search test result. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A voice mishearing turning into a wrong instruction.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Watch this for me: planning routine work centred on optional ios app. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Sunday 24 January evening or when I say stop. Quiet hours always apply."

**Run.** For planning routine work centred on optional ios app, Doti works the skill in order: (1) Test voice input on one real request and check transcription; (2) Search loaded history for a known decision; (3) Compare app versus texting for approvals. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (planning routine work centred on optional ios app), plus a plain statement of anything still open. That matches this skill's evidence bar: Transcription accuracy note plus search test result. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **A voice mishearing turning into a wrong instruction — the named risk for optional ios app: planning routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in optional ios app: planning routine, that means 'planning routine work centred on optional ios app' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Evidence for optional ios app: planning routine is present and checked at the source: Transcription accuracy note plus search test result.
- [ ] Inputs for optional ios app: planning routine were confirmed before starting, in particular: IOS version and account status.
- [ ] The approval gate held: nothing in optional ios app: planning routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Doti-specific, applied to optional ios app: planning routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For optional ios app: planning routine (planning routine work centred on optional ios app), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
