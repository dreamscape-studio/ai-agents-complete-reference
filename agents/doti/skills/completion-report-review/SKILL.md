---
name: doti-completion-report-review
description: "Completion Report Review with Doti, the texting AI assistant. Use when: Doti texts that a task is done."
---

# Completion Report Review (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Doti texts that a task is done.

## Steps
1. Separate what it found from what it did; both should be in the report.
2. Open at least one cited source or the actual sent/booked item yourself.
3. Check numbers, dates, names, and recipients character by character.
4. Reply with corrections immediately so memory does not keep the error.

## Guardrail
A fluent report is not evidence. Verify the artifact, not the summary.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Set this up as a persistent task: doti texts that a task is done. One-sentence outcome, deadline Thursday 07 January, before 20:00, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For doti texts that a task is done, Doti works the skill in order: (1) Separate what it found from what it did; both should be in the report; (2) Open at least one cited source or the actual sent/booked item yourself; (3) Check numbers, dates, names, and recipients character by character; (4) Reply with corrections immediately so memory does not keep the error. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (doti texts that a task is done), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **A fluent report is not evidence. Verify the artifact, not the summary — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The task record and the chat thread diverge, and two devices show two different truths.** Recovery: Keep intermediate state in the task only; chat carries pointers to it, not the state itself.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in completion report review (doti), that means 'doti texts that a task is done' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Evidence for completion report review (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Separate what it found from what it did; both should be in the report.
- [ ] The approval gate held: nothing in completion report review (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A standing rule created by one task is reviewed before it governs the next ten.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.
- Doti-specific, applied to completion report review (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For completion report review (doti) (doti texts that a task is done), this skill rests on documented Doti capability: texting a request the way you would text a person; Doti keeps working in the background after you put your phone down and texts back a report of what it found and did (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
