---
name: doti-channel-choice
description: "Channel Choice with Doti, the texting AI assistant. Use when: Choosing between iMessage, RCS, LINE, and the app."
---

# Channel Choice (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Choosing between iMessage, RCS, LINE, and the app.

## Steps
1. iMessage is documented on iPhone; RCS on iPhone and Android; LINE is a named channel in legal pages.
2. Pick the channel you already check; habit beats features.
3. Keep one primary channel so task history stays in one thread.
4. Confirm availability in your country; regional availability is NOT VERIFIED.

## Guardrail
Splitting tasks across channels splits context. One home thread, occasional exceptions.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: choosing between iMessage, RCS, LINE, and the app. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by the evening before 29 August."

**Run.** For choosing between iMessage, RCS, LINE, and the app, Doti works the skill in order: (1) IMessage is documented on iPhone; RCS on iPhone and Android; LINE is a named channel in legal pages; (2) Pick the channel you already check; habit beats features; (3) Keep one primary channel so task history stays in one thread; (4) Confirm availability in your country; regional availability is NOT VERIFIED. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (choosing between iMessage, RCS, LINE, and the app), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Splitting tasks across channels splits context. One home thread, occasional exceptions — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Triage labels bury a time-critical message under bulk categories.** Recovery: Whitelist senders/topics that always surface immediately, and audit the bulk folder weekly for misses.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in channel choice (doti), that means 'choosing between iMessage, RCS, LINE, and the app' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Evidence for channel choice (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: IMessage is documented on iPhone; RCS on iPhone and Android; LINE is a named channel in legal pages.
- [ ] The approval gate held: nothing in channel choice (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Doti-specific, applied to channel choice (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For channel choice (doti) (choosing between iMessage, RCS, LINE, and the app), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
