---
name: doti-slack-catchup
description: "Slack Catchup with Doti, the texting AI assistant. Use when: Slack is connected and channels moved while you were away."
---

# Slack Catchup (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Slack is connected and channels moved while you were away.

## Steps
1. Name channels and the time window; ask for decisions and mentions of you first.
2. Ask who owns each open item, with links to threads.
3. Draft replies for review; do not let catchup become auto-posting.
4. Mute or leave channels the catchup proves you never need.

## Guardrail
Slack summaries can misattribute. Open the thread before quoting anyone.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: slack is connected and channels moved while you were away. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by the evening before 15 July."

**Run.** For slack is connected and channels moved while you were away, Doti works the skill in order: (1) Name channels and the time window; ask for decisions and mentions of you first; (2) Ask who owns each open item, with links to threads; (3) Draft replies for review; do not let catchup become auto-posting; (4) Mute or leave channels the catchup proves you never need. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (slack is connected and channels moved while you were away), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Slack summaries can misattribute. Open the thread before quoting anyone — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Triage labels bury a time-critical message under bulk categories.** Recovery: Whitelist senders/topics that always surface immediately, and audit the bulk folder weekly for misses.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in slack catchup (doti), that means 'slack is connected and channels moved while you were away' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Evidence for slack catchup (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Name channels and the time window; ask for decisions and mentions of you first.
- [ ] The approval gate held: nothing in slack catchup (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Doti-specific, applied to slack catchup (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For slack catchup (doti) (slack is connected and channels moved while you were away), this skill rests on documented Doti capability: broader Google access depending on permissions: Drive, Docs, Sheets, Slides and Tasks (create/update/complete/delete), per the privacy policy (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
