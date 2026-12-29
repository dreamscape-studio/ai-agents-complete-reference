---
name: doti-fax-and-document-sending
description: "Fax and Document Sending with Doti, the texting AI assistant. Use when: Terms describe transmitting documents by fax at your direction."
---

# Fax and Document Sending (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Terms describe transmitting documents by fax at your direction.

## Steps
1. Confirm the exact recipient number and document version before anything sends.
2. Ask Doti to show the cover details and page count for approval.
3. Require transmission confirmation details afterward.
4. Verify receipt with the recipient for anything legal or medical.

## Guardrail
A fax to a wrong number is a disclosure. Approval gate, always.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this document task: terms describe transmitting documents by fax at your direction. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by the evening before 28 January."

**Run.** For terms describe transmitting documents by fax at your direction, Doti works the skill in order: (1) Confirm the exact recipient number and document version before anything sends; (2) Ask Doti to show the cover details and page count for approval; (3) Require transmission confirmation details afterward; (4) Verify receipt with the recipient for anything legal or medical. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (terms describe transmitting documents by fax at your direction), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **A fax to a wrong number is a disclosure. Approval gate, always — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A summary drops a clause, number, or deadline that changes the meaning.** Recovery: Spot-check every number, date, and obligation in the summary against the source text.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in fax and document sending (doti), that means 'terms describe transmitting documents by fax at your direction' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Confirm the delivered file opens, is the final version, and sits where the recipient will actually find it.
- [ ] Evidence for fax and document sending (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Confirm the exact recipient number and document version before anything sends.
- [ ] The approval gate held: nothing in fax and document sending (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Documents containing IDs, financial, health, or children's details get minimum-necessary sharing and named recipients only.
- Redaction is verified on the final file, not assumed from the draft that requested it.
- Doti-specific, applied to fax and document sending (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For fax and document sending (doti) (terms describe transmitting documents by fax at your direction), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
