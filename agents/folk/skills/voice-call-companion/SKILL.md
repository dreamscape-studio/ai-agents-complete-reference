---
name: voice-call-companion
description: "Voice Call Companion skill."
---

# Voice call companion skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Talk out loud in app/browser with call memory carried into texts.

## Folk-specific setup

Set call purpose, length, and follow-up summary format; confirm what from the call should be remembered.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Calls are transcribed/remembered; do not dictate secrets or codes.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Set this up carefully: talk out loud in app/browser with call memory carried into texts. Show me exactly what will be remembered, who or what can reference it, and how I erase it, before we rely on it. Review together on the evening before 14 September."

**Run.** For talk out loud in app/browser with call memory carried into texts, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a readable memory entry (or character/world definition) you can edit or erase, with its sharing setting visible, tied to this job (talk out loud in app/browser with call memory carried into texts), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Calls are transcribed/remembered; do not dictate secrets or codes — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Something told in one context (a character chat, a private thread) is referenced in another where it does not belong.** Recovery: Assume memory is shared across characters/threads unless documented otherwise; erase anything you would not want resurfaced.
- **Generated quiz material drifts from the actual syllabus or source notes.** Recovery: Ground questions in your own notes/materials and flag anything generated beyond them as unverified.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in voice call companion, that means 'talk out loud in app/browser with call memory carried into texts' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Test erasure on a low-stakes entry and confirm it no longer resurfaces.
- [ ] Confirm sharing settings on anything published, after the last edit, not before it.
- [ ] Evidence for voice call companion is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for voice call companion were confirmed before starting, in particular: Set call purpose, length, and follow-up summary format; confirm what from the call should be remembered.
- [ ] The approval gate held: nothing in voice call companion was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Other people's private details are not stored as memory facts about them without a need and a basis.
- Never tell the agent anything you would not want referenced in a group or character chat unless erasure is verified.
- Passwords, codes, IDs, and other people's private details do not belong in memory, stories, or shared items.
- Folk-specific, applied to voice call companion: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Study data stays minimum-necessary; do not paste other students' work or private details into shared threads.

## Capability grounding

For voice call companion (talk out loud in app/browser with call memory carried into texts), this skill rests on documented Folk capability: characters and worlds/stories you create or pick from a feed; character chats and roleplay are adults-only 18+ with an age check and never explicit per the FAQ, and voice calls in the iPhone app or browser are remembered like texts (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
