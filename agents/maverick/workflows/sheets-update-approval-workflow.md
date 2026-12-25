# Sheets update approval workflow with Maverick

[Maverick overview](../README.md) | [All Maverick workflows](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when Sheets update approval recurs often enough to deserve a fixed sequence instead of a fresh improvisation each time, and the output you need is rows added or values changed with totals recomputed.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: Google Sheets permission
- Deliverable: rows added or values changed with totals recomputed
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: cell range and new totals in the approval prompt

## Steps

1. Freeze the inputs: name Google Sheets permission, the date window with time zone, and who may be contacted or changed.
2. Ask Maverick for rows added or values changed with totals recomputed as a proposal first, with unknowns marked rather than guessed.
3. Check the proposal against the source yourself: cell range and new totals in the approval prompt.
4. Approve only the exact action shown; anything beyond it returns for a new approval, because the failure to prevent is overwriting a formula with a pasted value.
5. File the confirmation outside the chat and note one rule to tighten for next time.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Sheets update approval specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is overwriting a formula with a pasted value. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Cell range and new totals in the approval prompt.
- The deliverable itself (rows added or values changed with totals recomputed) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- What counts as one of the 500 Pro tasks, free-tier allowances, rollover, languages beyond English and country availability are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
