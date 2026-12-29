---
name: doti-web-form-preparation
description: "Web Form Preparation with Doti, the texting AI assistant. Use when: A form needs filling on a real website."
---

# Web Form Preparation (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A form needs filling on a real website.

## Steps
1. List every field value yourself; do not let Doti invent answers.
2. Ask Doti to fill, then text a summary or screenshot of all fields.
3. Reply with an explicit submit instruction only after review.
4. Ask for the confirmation number or page after submission.

## Guardrail
Submitted forms can be irreversible. The review gate is the whole skill.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: a form needs filling on a real website. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Sunday 15 August evening."

**Run.** For a form needs filling on a real website, Doti works the skill in order: (1) List every field value yourself; do not let Doti invent answers; (2) Ask Doti to fill, then text a summary or screenshot of all fields; (3) Reply with an explicit submit instruction only after review; (4) Ask for the confirmation number or page after submission. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (a form needs filling on a real website), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Submitted forms can be irreversible. The review gate is the whole skill — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Triage labels bury a time-critical message under bulk categories.** Recovery: Whitelist senders/topics that always surface immediately, and audit the bulk folder weekly for misses.
- **A draft answers an older message in the thread, not the latest one.** Recovery: Quote the exact message being answered in the decision list and re-check thread state before sending.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in web form preparation (doti), that means 'a form needs filling on a real website' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Evidence for web form preparation (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: List every field value yourself; do not let Doti invent answers.
- [ ] The approval gate held: nothing in web form preparation (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Group threads are treated as public to the group; nothing private is drafted into them.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Doti-specific, applied to web form preparation (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For web form preparation (doti) (a form needs filling on a real website), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
