# Security audit: Slides draft review (Maverick)

[Maverick overview](../README.md) | [All Maverick security audits](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use on a schedule, and after any incident, to audit who and what can reach Google Slides permission through Slides draft review, because the named risk is numbers on slides drifting from the source sheet.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: Google Slides permission
- Deliverable: a deck outline or slide edit reviewed before it is final
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: each figure traced to its source cell or document

## Steps

1. List every account, person and automation that can reach Google Slides permission, including ones you connected and forgot.
2. Check scopes: read versus write, send versus draft, share versus view; narrow anything wider than the job.
3. Test the dangerous path safely: confirm the system stops before numbers on slides drifting from the source sheet.
4. Verify the audit evidence: each figure traced to its source cell or document, plus a dated access list kept outside the product.
5. Revoke stale access at the provider, rotate any shared secret, and set the next audit date.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Slides draft review specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is numbers on slides drifting from the source sheet. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Each figure traced to its source cell or document.
- The deliverable itself (a deck outline or slide edit reviewed before it is final) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Voice calling, phone calls on your behalf and a native iOS/Android app are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
