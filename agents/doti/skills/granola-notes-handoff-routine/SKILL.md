---
name: doti-granola-notes-handoff-routine
description: "Granola Meeting Notes: Handoff Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Granola Meeting Notes: Handoff Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for handoff routine work centred on granola meeting notes. Documented basis: Granola is named in the privacy policy depending on availability. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Meetings whose notes Doti may read
- Action-item format you want back
- Confidential meetings excluded
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Test whether the connection is live for your account
2. Compare extracted actions against your own notes
3. Have owners confirm actions before they become tasks

## Guardrails specific to this skill
- Design against: Actions assigned to people who never agreed.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Sending meeting summaries waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Action list with owner confirmations. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Actions assigned to people who never agreed.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Work this document task: handoff routine work centred on granola meeting notes. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by Saturday 07 August, before 17:00."

**Run.** For handoff routine work centred on granola meeting notes, Doti works the skill in order: (1) Test whether the connection is live for your account; (2) Compare extracted actions against your own notes; (3) Have owners confirm actions before they become tasks. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (handoff routine work centred on granola meeting notes), plus a plain statement of anything still open. That matches this skill's evidence bar: Action list with owner confirmations. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **Actions assigned to people who never agreed — the named risk for granola meeting notes: handoff routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Sending/filing goes to the wrong recipient or folder, exposing the document beyond its audience.** Recovery: Confirm exact recipient/folder and sharing settings on the final artifact before the send, not from memory.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in granola meeting notes: handoff routine, that means 'handoff routine work centred on granola meeting notes' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm sharing permissions on the final file match the intended audience exactly.
- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Evidence for granola meeting notes: handoff routine is present and checked at the source: Action list with owner confirmations.
- [ ] Inputs for granola meeting notes: handoff routine were confirmed before starting, in particular: Meetings whose notes Doti may read.
- [ ] The approval gate held: nothing in granola meeting notes: handoff routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Originals are never overwritten by an agent draft; work on copies and keep your own export of anything important.
- Faxing, emailing, or submitting a document is an external action requiring your yes on the exact final version.
- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Doti-specific, applied to granola meeting notes: handoff routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For granola meeting notes: handoff routine (handoff routine work centred on granola meeting notes), this skill rests on documented Doti capability: finding an open calendar slot with a named person and sending the invite (Google account required) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
