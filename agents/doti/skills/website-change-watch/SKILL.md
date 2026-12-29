---
name: doti-website-change-watch
description: "Website Change Watch with Doti, the texting AI assistant. Use when: A page matters and changes without notifying you."
---

# Website Change Watch (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A page matters and changes without notifying you.

## Steps
1. Name the page, the exact element to watch, and what change counts.
2. Set check cadence and an end date; silence means no change.
3. Ask for the old and new text in the alert, with time checked.
4. Stop the watch when the decision it fed is made.

## Guardrail
Watching is sampling, not monitoring. Fast changes between checks can be missed.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Watch this for me: a page matters and changes without notifying you. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Sunday 18 July at 12:45 or when I say stop. Quiet hours always apply."

**Run.** For a page matters and changes without notifying you, Doti works the skill in order: (1) Name the page, the exact element to watch, and what change counts; (2) Set check cadence and an end date; silence means no change; (3) Ask for the old and new text in the alert, with time checked; (4) Stop the watch when the decision it fed is made. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (a page matters and changes without notifying you), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Watching is sampling, not monitoring. Fast changes between checks can be missed — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A confident summary rests on a stale page, a sponsored listing, or a review of a different model/variant.** Recovery: Require source links with dates, separate sponsored from organic results, and re-check the decisive spec on the maker's page.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in website change watch (doti), that means 'a page matters and changes without notifying you' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for website change watch (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Name the page, the exact element to watch, and what change counts.
- [ ] The approval gate held: nothing in website change watch (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Doti-specific, applied to website change watch (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.

## Capability grounding

For website change watch (doti) (a page matters and changes without notifying you), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
