---
name: doti-follow-up-texting
description: "Follow-Up Texting with Doti, the texting AI assistant. Use when: You need to continue or correct a task already in flight."
---

# Follow-Up Texting (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You need to continue or correct a task already in flight.

## Steps
1. Reference the task by name or date, not 'that thing'.
2. Say what changes and what stays the same.
3. Ask Doti to confirm the updated brief before continuing external actions.
4. If an action may already have executed, ask for status before any retry.

## Guardrail
Retries can duplicate sends, bookings, and submissions. Status first, retry second.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: continue or correct a task already in flight. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by the evening before 16 January."

**Run.** For continue or correct a task already in flight, Doti works the skill in order: (1) Reference the task by name or date, not 'that thing'; (2) Say what changes and what stays the same; (3) Ask Doti to confirm the updated brief before continuing external actions; (4) If an action may already have executed, ask for status before any retry. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (continue or correct a task already in flight), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Retries can duplicate sends, bookings, and submissions. Status first, retry second — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Times are quoted in the wrong timezone, so a departure, check-in, or cancellation deadline is misread by hours.** Recovery: Restate every time with its timezone and city, and cross-check against the airline/venue source before relying on it.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in follow-up texting (doti), that means 'continue or correct a task already in flight' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Evidence for follow-up texting (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Reference the task by name or date, not 'that thing'.
- [ ] The approval gate held: nothing in follow-up texting (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Doti-specific, applied to follow-up texting (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.

## Capability grounding

For follow-up texting (doti) (continue or correct a task already in flight), this skill rests on documented Doti capability: texting a request the way you would text a person; Doti keeps working in the background after you put your phone down and texts back a report of what it found and did (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
