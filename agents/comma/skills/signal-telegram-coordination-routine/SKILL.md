---
name: comma-signal-telegram-coordination-routine
description: "Signal and Telegram Channels: Coordination Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# Signal and Telegram Channels: Coordination Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for coordination routine work centred on signal and telegram channels. Documented basis: Signal and Telegram are documented capture and approval surfaces. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which chats the agent may see
- What a valid approval message looks like
- Sensitive topics banned from these channels
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Capture tasks from one chat for a week
2. Require the task link or ID in every approval
3. Test that a forwarded message cannot trigger action

## Guardrails specific to this skill
- Design against: Third-party messages treated as your instructions.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Actions triggered from messaging still pause at needs-review for consequential steps. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Capture log with task IDs created from messages. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Third-party messages treated as your instructions.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Work this inbox/thread for me: coordination routine work centred on signal and telegram channels. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Thursday 23 September at 13:30."

**Run.** For coordination routine work centred on signal and telegram channels, Comma works the skill in order: (1) Capture tasks from one chat for a week; (2) Require the task link or ID in every approval; (3) Test that a forwarded message cannot trigger action. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (coordination routine work centred on signal and telegram channels), plus a plain statement of anything still open. That matches this skill's evidence bar: Capture log with task IDs created from messages. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Third-party messages treated as your instructions — the named risk for signal and telegram channels: coordination routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in signal and telegram channels: coordination routine, that means 'coordination routine work centred on signal and telegram channels' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Evidence for signal and telegram channels: coordination routine is present and checked at the source: Capture log with task IDs created from messages.
- [ ] Inputs for signal and telegram channels: coordination routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in signal and telegram channels: coordination routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Comma-specific, applied to signal and telegram channels: coordination routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For signal and telegram channels: coordination routine (coordination routine work centred on signal and telegram channels), this skill rests on documented Comma capability: connected integrations (mail, calendar, Drive, chat channels) used inside persistent tasks with needs-review pauses (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
