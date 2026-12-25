---
name: martin-contact-confirmation-call-skill
description: Contact confirmation call discipline with Martin. Use when the deliverable is a call to a contact confirming a meeting, with a written outcome note and the approval gate must stay human.
---

# Contact confirmation call discipline (Martin)

[Martin overview](../../README.md) | [All Martin skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever contact confirmation call lands on you and the deliverable is a call to a contact confirming a meeting, with a written outcome note.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: iOS-synced contacts and the meeting details
- Deliverable: a call to a contact confirming a meeting, with a written outcome note
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: outcome note quoting time, place and who confirmed

## Steps

1. State the outcome in one sentence: a call to a contact confirming a meeting, with a written outcome note, from iOS-synced contacts and the meeting details, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify outcome note quoting time, place and who confirmed.
4. Approve the exact action only; treat the contact agreeing to something different from what was reported as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For contact confirmation call specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is the contact agreeing to something different from what was reported. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Outcome note quoting time, place and who confirmed.
- The deliverable itself (a call to a contact confirming a meeting, with a written outcome note) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Contact texting/calling requires phone-number connection and iOS contact sync; no Android app was found.
- Key background features (wake-up calls, digest, Cc-to-schedule, proactive drafts) are Pro features.
- Telegram scope beyond the app 1.5.100 release note is NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a message to Ruth about moving Wednesday's 14:00 plan, where the wording matters because Ruth has already rearranged once. The job is a call to a contact confirming a meeting, with a written outcome note. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: iOS-synced contacts and the meeting details, opened and checked before the request is sent
- Plus, stated up front: the exact recipient, the one fact that must land, and anything that must not be promised.

Request: "A call to a contact confirming a meeting, with a written outcome note. Constraints: the exact recipient, the one fact that must land, and anything that must not be promised. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Outcome note quoting time, place and who confirmed, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — the contact agreeing to something different from what was reported.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The draft is polite but commits you to a date, price or favour you never approved.** Recovery: strike the commitment, resend only the approved wording, and note the over-commitment pattern for the next draft.
- **The message goes to the wrong thread or a same-named contact.** Recovery: confirm recipient identity (number or handle, not just display name) in the approval step; if sent, correct it in the same thread immediately.
- **A reply is summarised as agreement when the contact actually asked a question or hedged.** Recovery: ask for the contact's exact words before acting on the supposed agreement.

## Verification checklist

- [ ] The evidence this skill promises actually exists: outcome note quoting time, place and who confirmed.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify outcome note quoting time, place and who confirmed".
- [ ] Recipient identity was confirmed beyond display name.
- [ ] The sent text matches the approved text word for word.
- [ ] Any reply relied on is quoted, not paraphrased.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Nothing is sent in your name without you seeing the exact final wording and recipient together.
- Contacts are told when an assistant is writing or calling for you where the relationship makes that material.
- Private details about third parties are not pasted into a thread to 'give context'.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Martin capability: calendar reading, creation, updating and rescheduling, including recurring events and Meet links; and to-dos, reminders and notes (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Related

- [Martin overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
