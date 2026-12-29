---
name: doti-sheet-question-answering
description: "Sheet Question Answering with Doti, the texting AI assistant. Use when: Answers live in a spreadsheet connected through Google."
---

# Sheet Question Answering (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Answers live in a spreadsheet connected through Google.

## Steps
1. Name the sheet, tab if known, and the exact question.
2. Ask Doti to show the cells or filters behind the answer.
3. Ask for the total and the count, so silent filter errors surface.
4. Do not let Doti edit the sheet during a question task unless you ask.

## Guardrail
A confident number from the wrong tab is still wrong. Ask for provenance.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this document task: answers live in a spreadsheet connected through Google. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by Thursday 28 October evening."

**Run.** For answers live in a spreadsheet connected through Google, Doti works the skill in order: (1) Name the sheet, tab if known, and the exact question; (2) Ask Doti to show the cells or filters behind the answer; (3) Ask for the total and the count, so silent filter errors surface; (4) Do not let Doti edit the sheet during a question task unless you ask. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (answers live in a spreadsheet connected through Google), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **A confident number from the wrong tab is still wrong. Ask for provenance — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A summary drops a clause, number, or deadline that changes the meaning.** Recovery: Spot-check every number, date, and obligation in the summary against the source text.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in sheet question answering (doti), that means 'answers live in a spreadsheet connected through Google' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Confirm the delivered file opens, is the final version, and sits where the recipient will actually find it.
- [ ] Evidence for sheet question answering (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Name the sheet, tab if known, and the exact question.
- [ ] The approval gate held: nothing in sheet question answering (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Faxing, emailing, or submitting a document is an external action requiring your yes on the exact final version.
- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Documents containing IDs, financial, health, or children's details get minimum-necessary sharing and named recipients only.
- Doti-specific, applied to sheet question answering (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For sheet question answering (doti) (answers live in a spreadsheet connected through Google), this skill rests on documented Doti capability: broader Google access depending on permissions: Drive, Docs, Sheets, Slides and Tasks (create/update/complete/delete), per the privacy policy (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
