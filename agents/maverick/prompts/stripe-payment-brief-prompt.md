# Prompt: Stripe payment brief with the gate kept in (Maverick)

[Maverick overview](../README.md) | [All Maverick prompts](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use this copy-ready prompt when you want payments, failures and disputes summarised with amounts from a reported Stripe integration without surrendering the approval decision.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a reported Stripe integration
- Deliverable: payments, failures and disputes summarised with amounts
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: amounts reconciled against the Stripe dashboard

## Steps

1. Replace every bracket before sending; a prompt with brackets left in is an instruction to guess.
2. Send the prompt below through your normal Maverick channel.
3. Read the proposal against a reported Stripe integration yourself; verify amounts reconciled against the Stripe dashboard.
4. Approve, edit or reject explicitly; silence is not approval.
5. File the confirmation and note whether treating a summary as authority to refund was avoided or merely lucky.

## Prompt

```text
Help me with Stripe payment brief. Source: a reported Stripe integration. I need payments, failures and disputes summarised with amounts by [date and time zone]. Constraints: [budget ceiling], [who may be contacted], and ask me before anything is sent, booked, paid, shared or changed. Mark anything you cannot verify as NOT VERIFIED instead of guessing. Show me the exact action you propose, then wait for my approval. When done, send confirmation I can check: amounts reconciled against the Stripe dashboard.
```

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Stripe payment brief specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is treating a summary as authority to refund. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Amounts reconciled against the Stripe dashboard.
- The deliverable itself (payments, failures and disputes summarised with amounts) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- The exact integration catalogue and whether 'hundreds' counts actions rather than apps is NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)

## Copy-ready prompt

```text
Help me with stripe payment brief prompt.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
