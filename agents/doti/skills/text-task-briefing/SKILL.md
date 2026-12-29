---
name: doti-text-task-briefing
description: "Text Task Briefing with Doti, the texting AI assistant. Use when: You are about to text Doti a task bigger than a quick question."
---

# Text Task Briefing (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You are about to text Doti a task bigger than a quick question.

## Steps
1. State the outcome first: what done looks like, in one sentence.
2. Add the constraints Doti cannot guess: budget, deadline, location, must-nots.
3. Name the approval gate: research freely, but ask before sending, booking, buying, or submitting.
4. Say how to report back: short text summary first, links or table after.
5. End with a stop condition or date so background work does not run forever.

## Guardrail
A vague brief plus background autonomy produces confident, wrong work. The gate sentence is not optional for external actions.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Set this up as a persistent task: you are about to text Doti a task bigger than a quick question. One-sentence outcome, deadline the evening before 30 January, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For you are about to text Doti a task bigger than a quick question, Doti works the skill in order: (1) State the outcome first: what done looks like, in one sentence; (2) Add the constraints Doti cannot guess: budget, deadline, location, must-nots; (3) Name the approval gate: research freely, but ask before sending, booking, buying, or submitting; (4) Say how to report back: short text summary first, links or table after. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (you are about to text Doti a task bigger than a quick question), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **A vague brief plus background autonomy produces confident, wrong work. The gate sentence is not optional for external actions — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Parallel or queued tasks collide on the same file, account, or recipient and overwrite each other's state.** Recovery: Give each task exclusive scope (paths, accounts, recipients) and a single integration point that merges results in order.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in text task briefing (doti), that means 'you are about to text Doti a task bigger than a quick question' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm cost/credits used by this task type were recorded against the ceiling.
- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Evidence for text task briefing (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: State the outcome first: what done looks like, in one sentence.
- [ ] The approval gate held: nothing in text task briefing (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- A standing rule created by one task is reviewed before it governs the next ten.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.
- Doti-specific, applied to text task briefing (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.

## Capability grounding

For text task briefing (doti) (you are about to text Doti a task bigger than a quick question), this skill rests on documented Doti capability: texting a request the way you would text a person; Doti keeps working in the background after you put your phone down and texts back a report of what it found and did (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
