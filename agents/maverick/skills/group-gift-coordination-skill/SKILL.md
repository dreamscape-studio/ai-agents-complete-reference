---
name: maverick-group-gift-coordination-skill
description: Group gift coordination discipline with Maverick. Use when the deliverable is a group gift shortlist with a per-person ceiling and one buyer and the approval gate must stay human.
---

# Group gift coordination discipline (Maverick)

[Maverick overview](../../README.md) | [All Maverick skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever group gift coordination lands on you and the deliverable is a group gift shortlist with a per-person ceiling and one buyer.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a group chat plus approval before paying
- Deliverable: a group gift shortlist with a per-person ceiling and one buyer
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: ceiling, buyer and split confirmed in the thread before purchase

## Steps

1. State the outcome in one sentence: a group gift shortlist with a per-person ceiling and one buyer, from a group chat plus approval before paying, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify ceiling, buyer and split confirmed in the thread before purchase.
4. Approve the exact action only; treat one person paying before the group agreed the amount as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For group gift coordination specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is one person paying before the group agreed the amount. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Ceiling, buyer and split confirmed in the thread before purchase.
- The deliverable itself (a group gift shortlist with a per-person ceiling and one buyer) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Voice calling, phone calls on your behalf and a native iOS/Android app are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a weekly shop with a USD 64 ceiling, two items that must be the exact brand, and a list Carlos edited twice. The job is a group gift shortlist with a per-person ceiling and one buyer. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: a group chat plus approval before paying, opened and checked before the request is sent
- Plus, stated up front: the final list version, acceptable substitutions, and the hard spend ceiling including fees.

Request: "A group gift shortlist with a per-person ceiling and one buyer. Constraints: the final list version, acceptable substitutions, and the hard spend ceiling including fees. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Ceiling, buyer and split confirmed in the thread before purchase, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — one person paying before the group agreed the amount.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **Substitutions quietly replace allergy-safe or exact-brand items with lookalikes.** Recovery: mark no-substitute items explicitly and review the substitution list before checkout.
- **The basket total is under ceiling but delivery and service fees push it over.** Recovery: judge the order on the final charged total, fees included, before approving.
- **An old list version is ordered, duplicating what is already at home.** Recovery: pin the list by its last-edited time and confirm the agent is reading that version.

## Verification checklist

- [ ] The evidence this skill promises actually exists: ceiling, buyer and split confirmed in the thread before purchase.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify ceiling, buyer and split confirmed in the thread before purchase".
- [ ] The ordered list is the final version you approved.
- [ ] No-substitute items were not substituted.
- [ ] The charged total, fees included, is within ceiling.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Checkout is a payment: the final total and recipient store are approved by you, every time.
- Saved payment methods are used only within the ceiling you set for this order.
- Household consumption details are not shared beyond what the order itself requires.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Maverick capability: group-chat coordination, where other participants' messages are processed (see [capabilities](../../capabilities.md)). The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
## Related

- [Maverick overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
