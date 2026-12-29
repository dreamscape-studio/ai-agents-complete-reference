---
name: doti-doc-summary-texting
description: "Doc Summary Texting with Doti, the texting AI assistant. Use when: A long document needs to become a readable text."
---

# Doc Summary Texting (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A long document needs to become a readable text.

## Steps
1. Ask for decisions, deadlines, and numbers first; background last.
2. Require page or section references for load-bearing claims.
3. Ask what the document asks of you personally.
4. Keep the original link with the summary for later verification.

## Guardrail
Summaries drop caveats. Read the original before signing or paying.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this document task: a long document needs to become a readable text. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by Friday 22 October, before 18:00."

**Run.** For a long document needs to become a readable text, Doti works the skill in order: (1) Ask for decisions, deadlines, and numbers first; background last; (2) Require page or section references for load-bearing claims; (3) Ask what the document asks of you personally; (4) Keep the original link with the summary for later verification. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (a long document needs to become a readable text), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Summaries drop caveats. Read the original before signing or paying — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The output is built from an outdated copy, so correct-looking work answers the wrong version.** Recovery: Name the source file and its modified date in the brief; verify version before work starts and again before delivery.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in doc summary texting (doti), that means 'a long document needs to become a readable text' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Confirm the delivered file opens, is the final version, and sits where the recipient will actually find it.
- [ ] Evidence for doc summary texting (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Ask for decisions, deadlines, and numbers first; background last.
- [ ] The approval gate held: nothing in doc summary texting (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Documents containing IDs, financial, health, or children's details get minimum-necessary sharing and named recipients only.
- Redaction is verified on the final file, not assumed from the draft that requested it.
- Originals are never overwritten by an agent draft; work on copies and keep your own export of anything important.
- Doti-specific, applied to doc summary texting (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For doc summary texting (doti) (a long document needs to become a readable text), this skill rests on documented Doti capability: broader Google access depending on permissions: Drive, Docs, Sheets, Slides and Tasks (create/update/complete/delete), per the privacy policy (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
