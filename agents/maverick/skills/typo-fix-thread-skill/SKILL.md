---
name: maverick-typo-fix-thread-skill
description: Typo fix in a thread discipline with Maverick. Use when the deliverable is a corrected message with tone preserved and changes visible and the approval gate must stay human.
---

# Typo fix in a thread discipline (Maverick)

[Maverick overview](../../README.md) | [All Maverick skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever typo fix in a thread lands on you and the deliverable is a corrected message with tone preserved and changes visible.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a pasted draft by text
- Deliverable: a corrected message with tone preserved and changes visible
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: diff between original and corrected text reviewed

## Steps

1. State the outcome in one sentence: a corrected message with tone preserved and changes visible, from a pasted draft by text, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify diff between original and corrected text reviewed.
4. Approve the exact action only; treat a 'fix' that changes meaning or softens a firm message as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For typo fix in a thread specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is a 'fix' that changes meaning or softens a firm message. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Diff between original and corrected text reviewed.
- The deliverable itself (a corrected message with tone preserved and changes visible) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Operator identity differs between current official terms (DCS DIGITAL SRL, Romania) and older secondary listings (Moldova); which entity you contract with is NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a message to Carlos about moving Tuesday's 09:30 plan, where the wording matters because Carlos has already rearranged once. The job is a corrected message with tone preserved and changes visible. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: a pasted draft by text, opened and checked before the request is sent
- Plus, stated up front: the exact recipient, the one fact that must land, and anything that must not be promised.

Request: "A corrected message with tone preserved and changes visible. Constraints: the exact recipient, the one fact that must land, and anything that must not be promised. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Diff between original and corrected text reviewed, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — a 'fix' that changes meaning or softens a firm message.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The draft is polite but commits you to a date, price or favour you never approved.** Recovery: strike the commitment, resend only the approved wording, and note the over-commitment pattern for the next draft.
- **The message goes to the wrong thread or a same-named contact.** Recovery: confirm recipient identity (number or handle, not just display name) in the approval step; if sent, correct it in the same thread immediately.
- **A reply is summarised as agreement when the contact actually asked a question or hedged.** Recovery: ask for the contact's exact words before acting on the supposed agreement.

## Verification checklist

- [ ] The evidence this skill promises actually exists: diff between original and corrected text reviewed.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify diff between original and corrected text reviewed".
- [ ] Recipient identity was confirmed beyond display name.
- [ ] The sent text matches the approved text word for word.
- [ ] Any reply relied on is quoted, not paraphrased.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Nothing is sent in your name without you seeing the exact final wording and recipient together.
- Contacts are told when an assistant is writing or calling for you where the relationship makes that material.
- Private details about third parties are not pasted into a thread to 'give context'.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Maverick capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
## Related

- [Maverick overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
