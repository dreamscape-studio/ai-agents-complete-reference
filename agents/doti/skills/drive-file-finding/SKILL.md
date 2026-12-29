---
name: doti-drive-file-finding
description: "Drive File Finding with Doti, the texting AI assistant. Use when: A file exists somewhere in Drive and you cannot recall its name."
---

# Drive File Finding (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A file exists somewhere in Drive and you cannot recall its name.

## Steps
1. Describe content, approximate date, and who shared it, not just a guessed title.
2. Ask for the link plus last-modified date and owner to confirm it is the right version.
3. Ask Doti not to move, rename, or share anything during the search.
4. Note the folder path so you can find it without help next time.

## Guardrail
Doti inherits your Drive access, including files others shared. Search is read-only only if you say so.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this document task: a file exists somewhere in Drive and you cannot recall its name. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by Tuesday 19 January, before 17:00."

**Run.** For a file exists somewhere in Drive and you cannot recall its name, Doti works the skill in order: (1) Describe content, approximate date, and who shared it, not just a guessed title; (2) Ask for the link plus last-modified date and owner to confirm it is the right version; (3) Ask Doti not to move, rename, or share anything during the search; (4) Note the folder path so you can find it without help next time. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (a file exists somewhere in Drive and you cannot recall its name), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Doti inherits your Drive access, including files others shared. Search is read-only only if you say so — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The output is built from an outdated copy, so correct-looking work answers the wrong version.** Recovery: Name the source file and its modified date in the brief; verify version before work starts and again before delivery.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in drive file finding (doti), that means 'a file exists somewhere in Drive and you cannot recall its name' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Confirm the delivered file opens, is the final version, and sits where the recipient will actually find it.
- [ ] Evidence for drive file finding (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Describe content, approximate date, and who shared it, not just a guessed title.
- [ ] The approval gate held: nothing in drive file finding (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Originals are never overwritten by an agent draft; work on copies and keep your own export of anything important.
- Faxing, emailing, or submitting a document is an external action requiring your yes on the exact final version.
- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Doti-specific, applied to drive file finding (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For drive file finding (doti) (a file exists somewhere in Drive and you cannot recall its name), this skill rests on documented Doti capability: broader Google access depending on permissions: Drive, Docs, Sheets, Slides and Tasks (create/update/complete/delete), per the privacy policy (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
