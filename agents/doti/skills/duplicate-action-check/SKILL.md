---
name: doti-duplicate-action-check
description: "Duplicate Action Check with Doti, the texting AI assistant. Use when: A task timed out or seemed to fail mid-action."
---

# Duplicate Action Check (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A task timed out or seemed to fail mid-action.

## Steps
1. Do not re-ask yet. Ask Doti for the status and any confirmation identifiers.
2. Check the destination yourself: sent mail, orders, bookings, submissions.
3. Only retry after confirming nothing executed, and say so explicitly.
4. Note the incident; repeated duplicates mean tighter gates.

## Guardrail
Retries are documented behavior. Duplicates are a known failure mode, not bad luck.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: a task timed out or seemed to fail mid-action. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Sunday 28 March evening."

**Run.** For a task timed out or seemed to fail mid-action, Doti works the skill in order: (1) Do not re-ask yet. Ask Doti for the status and any confirmation identifiers; (2) Check the destination yourself: sent mail, orders, bookings, submissions; (3) Only retry after confirming nothing executed, and say so explicitly; (4) Note the incident; repeated duplicates mean tighter gates. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (a task timed out or seemed to fail mid-action), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Retries are documented behavior. Duplicates are a known failure mode, not bad luck — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Triage labels bury a time-critical message under bulk categories.** Recovery: Whitelist senders/topics that always surface immediately, and audit the bulk folder weekly for misses.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in duplicate action check (doti), that means 'a task timed out or seemed to fail mid-action' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Evidence for duplicate action check (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Do not re-ask yet. Ask Doti for the status and any confirmation identifiers.
- [ ] The approval gate held: nothing in duplicate action check (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Group threads are treated as public to the group; nothing private is drafted into them.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Doti-specific, applied to duplicate action check (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For duplicate action check (doti) (a task timed out or seemed to fail mid-action), this skill rests on documented Doti capability: texting a request the way you would text a person; Doti keeps working in the background after you put your phone down and texts back a report of what it found and did (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
