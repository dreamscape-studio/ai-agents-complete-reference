---
name: inbox-triage
description: "Inbox Triage skill."
---

# Inbox triage skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Sort Gmail/Outlook mail into urgent, needs-reply, and FYI with drafts.

## Folk-specific setup

Connect email read-only first; define urgent senders/topics; require draft approval before any send.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Never auto-send; review drafts for tone, facts, and recipients.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Work this inbox/thread for me: sort Gmail/Outlook mail into urgent, needs-reply, and FYI with drafts. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Saturday 18 September evening."

**Run.** For sort Gmail/Outlook mail into urgent, needs-reply, and FYI with drafts, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (sort Gmail/Outlook mail into urgent, needs-reply, and FYI with drafts), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Never auto-send; review drafts for tone, facts, and recipients — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in inbox triage, that means 'sort Gmail/Outlook mail into urgent, needs-reply, and FYI with drafts' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Evidence for inbox triage is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for inbox triage were confirmed before starting, in particular: Connect email read-only first; define urgent senders/topics; require draft approval before any send.
- [ ] The approval gate held: nothing in inbox triage was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Folk-specific, applied to inbox triage: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For inbox triage (sort Gmail/Outlook mail into urgent, needs-reply, and FYI with drafts), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'sort Gmail/Outlook mail into urgent, needs-reply, and FYI with drafts' with a low-stakes run before relying on it.
