---
name: martin-contact-call-briefing
description: Contact Call Briefing with Martin, the single-user executive-assistant style agent. Use when martin is documented to call contacts and converse on your behalf after phone connection and iOS contact sync.
---

# Contact Call Briefing (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Martin is documented to call contacts and converse on your behalf after phone connection and iOS contact sync.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Write the call goal, the exact question to answer and what Martin may not agree to
2. Give fallback wording for voicemail
3. Require a same-day report: reached whom, what was said, what was promised
4. Review the first calls in full before widening scope

## Guardrail
Calling in your name is the highest-trust feature; start with low-stakes confirmations only.

## Evidence of done
Call report checked against the outcome, for example a confirmed appointment.

## Worked example

Scenario: a message to Jonas about moving Tuesday's 17:45 plan, where the wording matters because Jonas has already rearranged once. The job is contact call briefing. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "contact call briefing", gathered before the request is sent
- Plus, stated up front: the exact recipient, the one fact that must land, and anything that must not be promised.

Request: "Contact call briefing. Constraints: the exact recipient, the one fact that must land, and anything that must not be promised. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Call report checked against the outcome, for example a confirmed appointment, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — calling in your name is the highest-trust feature; start with low-stakes confirmations only.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The draft is polite but commits you to a date, price or favour you never approved.** Recovery: strike the commitment, resend only the approved wording, and note the over-commitment pattern for the next draft.
- **The message goes to the wrong thread or a same-named contact.** Recovery: confirm recipient identity (number or handle, not just display name) in the approval step; if sent, correct it in the same thread immediately.
- **A reply is summarised as agreement when the contact actually asked a question or hedged.** Recovery: ask for the contact's exact words before acting on the supposed agreement.

## Verification checklist

- [ ] The evidence this skill promises actually exists: call report checked against the outcome, for example a confirmed appointment.
- [ ] The middle step was really done, not skipped: "require a same-day report: reached whom, what was said, what was promised".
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

This skill sits on documented Martin capability: research tasks; and texting and calling contacts, which requires phone-number connection and iOS contact sync (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.
