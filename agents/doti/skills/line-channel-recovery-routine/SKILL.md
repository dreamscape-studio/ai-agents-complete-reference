---
name: doti-line-channel-recovery-routine
description: "LINE Channel: Recovery Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# LINE Channel: Recovery Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for recovery routine work centred on line channel. Documented basis: a LINE channel is documented alongside iMessage and RCS. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Why LINE fits your contacts or region
- Message-length and formatting limits
- Which requests belong on which channel
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Send one complete request over LINE and compare handling
2. Keep approvals on one canonical channel
3. Audit a week for channel confusion

## Guardrails specific to this skill
- Design against: Approvals scattered across channels with no single record.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Consequential confirmations happen on your canonical channel only. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel comparison note with response quality marks. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals scattered across channels with no single record.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: recovery routine work centred on line channel. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Wednesday 12 May, before 20:00."

**Run.** For recovery routine work centred on line channel, Doti works the skill in order: (1) Send one complete request over LINE and compare handling; (2) Keep approvals on one canonical channel; (3) Audit a week for channel confusion. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (recovery routine work centred on line channel), plus a plain statement of anything still open. That matches this skill's evidence bar: Channel comparison note with response quality marks. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **Approvals scattered across channels with no single record — the named risk for line channel: recovery routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Triage labels bury a time-critical message under bulk categories.** Recovery: Whitelist senders/topics that always surface immediately, and audit the bulk folder weekly for misses.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in line channel: recovery routine, that means 'recovery routine work centred on line channel' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Evidence for line channel: recovery routine is present and checked at the source: Channel comparison note with response quality marks.
- [ ] Inputs for line channel: recovery routine were confirmed before starting, in particular: Which requests belong on which channel.
- [ ] The approval gate held: nothing in line channel: recovery routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Group threads are treated as public to the group; nothing private is drafted into them.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Doti-specific, applied to line channel: recovery routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For line channel: recovery routine (recovery routine work centred on line channel), this skill rests on documented Doti capability: scheduled routines (for example a 7 AM weekday headline roundup) and persistent memory of preferences, people and projects until deleted or expired (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
