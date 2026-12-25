# Operator identity check without barriers: screen-reader order and heading structure (Maverick)

[Maverick overview](../README.md) | [All Maverick accessibility](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when operator identity check must work for someone facing this barrier: screen-reader order and heading structure. Test with the actual person, not a persona.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: official terms and privacy policy
- Deliverable: the contracting entity confirmed from current official terms before paying
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: entity name, country and governing law quoted from the terms

## Steps

1. Name the barrier precisely (screen-reader order and heading structure) and the person affected; do not design for a generic user.
2. Walk operator identity check end to end using only the accessible path, noting every point where the contracting entity confirmed from current official terms before paying becomes hard to reach or check.
3. Remove or work around each barrier: shorter messages, written confirmations, larger targets, or a human fallback.
4. Verify with the person that entity name, country and governing law quoted from the terms is achievable without help they did not ask for.
5. Record what still fails, including any risk of paying an entity different from the one in older listings, as an open item rather than a solved claim.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For operator identity check specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is paying an entity different from the one in older listings. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Entity name, country and governing law quoted from the terms.
- The deliverable itself (the contracting entity confirmed from current official terms before paying) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- WhatsApp and SMS channels are NOT VERIFIED; the official messages page lists iMessage and Telegram
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
