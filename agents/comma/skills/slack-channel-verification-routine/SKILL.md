---
name: comma-slack-channel-verification-routine
description: "Slack Channel Operations: Verification Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# Slack Channel Operations: Verification Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for verification routine work centred on slack channel operations. Documented basis: messaging channels can capture and approve work. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Channels where the agent may read or post
- Approval format that counts as your yes
- Quiet hours per channel
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Start in a private channel with only you
2. Require totals and recipients echoed before any approval counts
3. Review a week of channel actions against the task board

## Guardrails specific to this skill
- Design against: Approvals given casually in chat being treated as blanket consent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Posting in shared channels in your name waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel log reconciled with task states. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals given casually in chat being treated as blanket consent.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Work this inbox/thread for me: verification routine work centred on slack channel operations. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Saturday 13 February, before 17:00."

**Run.** For verification routine work centred on slack channel operations, Comma works the skill in order: (1) Start in a private channel with only you; (2) Require totals and recipients echoed before any approval counts; (3) Review a week of channel actions against the task board. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (verification routine work centred on slack channel operations), plus a plain statement of anything still open. That matches this skill's evidence bar: Channel log reconciled with task states. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Approvals given casually in chat being treated as blanket consent — the named risk for slack channel operations: verification routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in slack channel operations: verification routine, that means 'verification routine work centred on slack channel operations' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Evidence for slack channel operations: verification routine is present and checked at the source: Channel log reconciled with task states.
- [ ] Inputs for slack channel operations: verification routine were confirmed before starting, in particular: Quiet hours per channel.
- [ ] The approval gate held: nothing in slack channel operations: verification routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Comma-specific, applied to slack channel operations: verification routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For slack channel operations: verification routine (verification routine work centred on slack channel operations), this skill rests on documented Comma capability: connected integrations (mail, calendar, Drive, chat channels) used inside persistent tasks with needs-review pauses (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
