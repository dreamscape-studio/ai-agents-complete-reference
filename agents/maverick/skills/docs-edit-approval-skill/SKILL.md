---
name: maverick-docs-edit-approval-skill
description: Docs edit approval discipline with Maverick. Use when the deliverable is a document edit proposed as a visible change before applying and the approval gate must stay human.
---

# Docs edit approval discipline (Maverick)

[Maverick overview](../../README.md) | [All Maverick skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever Docs edit approval lands on you and the deliverable is a document edit proposed as a visible change before applying.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: Google Docs permission
- Deliverable: a document edit proposed as a visible change before applying
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: changed paragraphs shown, not only a success message

## Steps

1. State the outcome in one sentence: a document edit proposed as a visible change before applying, from Google Docs permission, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify changed paragraphs shown, not only a success message.
4. Approve the exact action only; treat an edit that rewrites your position, not just your prose as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Docs edit approval specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is an edit that rewrites your position, not just your prose. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Changed paragraphs shown, not only a success message.
- The deliverable itself (a document edit proposed as a visible change before applying) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- WhatsApp and SMS channels are NOT VERIFIED; the official messages page lists iMessage and Telegram
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a 12-page PDF plus a spreadsheet whose totals must agree before either is shared with Sam. The job is a document edit proposed as a visible change before applying. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: Google Docs permission, opened and checked before the request is sent
- Plus, stated up front: the exact file version, which pages or sheets matter, and who the output may be shown to.

Request: "A document edit proposed as a visible change before applying. Constraints: the exact file version, which pages or sheets matter, and who the output may be shown to. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Changed paragraphs shown, not only a success message, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — an edit that rewrites your position, not just your prose.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The summary is built from an older version of the file while a newer one sits in the same folder.** Recovery: pin the file by name, date and size in the request, and have the agent quote those back before summarising.
- **Numbers are lifted from a table but a footnote or second sheet reverses their meaning.** Recovery: require every quoted figure to carry its page or cell reference so you can check it in seconds.
- **Sharing settings are widened to 'anyone with the link' to make delivery easier.** Recovery: share to named people only, then verify the sharing list after the change.

## Verification checklist

- [ ] The evidence this skill promises actually exists: changed paragraphs shown, not only a success message.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify changed paragraphs shown, not only a success message".
- [ ] The file version summarised is the version you named.
- [ ] Quoted figures carry page or cell references and check out.
- [ ] The sharing list after the change contains only intended people.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Redact identifiers the recipient does not need before a file leaves your accounts.
- Sharing changes name the exact people added or removed; link-wide access is never the shortcut.
- The original file is never edited in place when a copy would do.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Maverick capability: Drive/Docs/Sheets/Slides and Forms actions described in the official privacy policy (see [capabilities](../../capabilities.md)). The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
## Related

- [Maverick overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
