# Wrong-recipient catch without barriers: low-bandwidth or intermittent connectivity (Maverick)

[Maverick overview](../README.md) | [All Maverick accessibility](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when wrong-recipient catch must work for someone facing this barrier: low-bandwidth or intermittent connectivity. Test with the actual person, not a persona.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: an approval prompt
- Deliverable: a prompt declined because the recipient was wrong, then corrected
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: decline recorded and the corrected prompt re-read in full

## Steps

1. Name the barrier precisely (low-bandwidth or intermittent connectivity) and the person affected; do not design for a generic user.
2. Walk wrong-recipient catch end to end using only the accessible path, noting every point where a prompt declined because the recipient was wrong, then corrected becomes hard to reach or check.
3. Remove or work around each barrier: shorter messages, written confirmations, larger targets, or a human fallback.
4. Verify with the person that decline recorded and the corrected prompt re-read in full is achievable without help they did not ask for.
5. Record what still fails, including any risk of approving quickly because the wording looked right, as an open item rather than a solved claim.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For wrong-recipient catch specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is approving quickly because the wording looked right. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Decline recorded and the corrected prompt re-read in full.
- The deliverable itself (a prompt declined because the recipient was wrong, then corrected) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Operator identity differs between current official terms (DCS DIGITAL SRL, Romania) and older secondary listings (Moldova); which entity you contract with is NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
