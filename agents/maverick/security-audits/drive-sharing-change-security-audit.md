# Security audit: Drive sharing change (Maverick)

[Maverick overview](../README.md) | [All Maverick security audits](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use on a schedule, and after any incident, to audit who and what can reach Google Drive permission through Drive sharing change, because the named risk is a link becoming public when one person was intended.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: Google Drive permission
- Deliverable: a file's sharing widened or narrowed to named people
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: sharing list after the change matches the approved list

## Steps

1. List every account, person and automation that can reach Google Drive permission, including ones you connected and forgot.
2. Check scopes: read versus write, send versus draft, share versus view; narrow anything wider than the job.
3. Test the dangerous path safely: confirm the system stops before a link becoming public when one person was intended.
4. Verify the audit evidence: sharing list after the change matches the approved list, plus a dated access list kept outside the product.
5. Revoke stale access at the provider, rotate any shared secret, and set the next audit date.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Drive sharing change specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is a link becoming public when one person was intended. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Sharing list after the change matches the approved list.
- The deliverable itself (a file's sharing widened or narrowed to named people) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- What counts as one of the 500 Pro tasks, free-tier allowances, rollover, languages beyond English and country availability are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
