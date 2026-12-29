---
name: doti-irreversible-action-review
description: "Irreversible Action Review with Doti, the texting AI assistant. Use when: An action cannot be undone once executed."
---

# Irreversible Action Review (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
An action cannot be undone once executed.

## Steps
1. Identify irreversibility before approval: sent, submitted, non-refundable, deleted.
2. Demand the exact artifact: full message, full form, full price breakdown.
3. Sleep on large irreversible actions when the deadline allows.
4. Save confirmations outside the chat.

## Guardrail
Cancelling a task does not reverse a completed external action.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Set this up as a persistent task: an action cannot be undone once executed. One-sentence outcome, deadline Sunday 29 August at 15:15, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For an action cannot be undone once executed, Doti works the skill in order: (1) Identify irreversibility before approval: sent, submitted, non-refundable, deleted; (2) Demand the exact artifact: full message, full form, full price breakdown; (3) Sleep on large irreversible actions when the deadline allows; (4) Save confirmations outside the chat. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (an action cannot be undone once executed), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Cancelling a task does not reverse a completed external action — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in irreversible action review (doti), that means 'an action cannot be undone once executed' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Evidence for irreversible action review (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Identify irreversibility before approval: sent, submitted, non-refundable, deleted.
- [ ] The approval gate held: nothing in irreversible action review (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.
- Cost per task type is reported during the first two weeks; vague metering is where surprise bills come from.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- Doti-specific, applied to irreversible action review (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For irreversible action review (doti) (an action cannot be undone once executed), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
