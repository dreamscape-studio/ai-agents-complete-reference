---
name: doti-project-continuity
description: "Project Continuity with Doti, the texting AI assistant. Use when: A project spans weeks and you want Doti to hold the thread."
---

# Project Continuity (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A project spans weeks and you want Doti to hold the thread.

## Steps
1. Open with a project brief: goal, status, decisions, next step.
2. Text outcomes after each work session in two or three lines.
3. Ask for a where-we-left-off brief before each session.
4. Archive explicitly when done so stale context stops leaking into new work.

## Guardrail
Continuity is only as good as your updates. Doti cannot remember what happened offline.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: a project spans weeks and you want Doti to hold the thread. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Monday 22 March, before 19:00."

**Run.** For a project spans weeks and you want Doti to hold the thread, Doti works the skill in order: (1) Open with a project brief: goal, status, decisions, next step; (2) Text outcomes after each work session in two or three lines; (3) Ask for a where-we-left-off brief before each session; (4) Archive explicitly when done so stale context stops leaking into new work. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (a project spans weeks and you want Doti to hold the thread), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Continuity is only as good as your updates. Doti cannot remember what happened offline — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Triage labels bury a time-critical message under bulk categories.** Recovery: Whitelist senders/topics that always surface immediately, and audit the bulk folder weekly for misses.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in project continuity (doti), that means 'a project spans weeks and you want Doti to hold the thread' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Evidence for project continuity (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Open with a project brief: goal, status, decisions, next step.
- [ ] The approval gate held: nothing in project continuity (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Doti-specific, applied to project continuity (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

No documented Doti capability in [Capabilities](../../capabilities.md) matches 'a project spans weeks and you want Doti to hold the thread' directly, so treat agent support for this exact workflow as NOT VERIFIED; the safety rules in [Safety and privacy](../../safety-and-privacy.md) still apply. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
