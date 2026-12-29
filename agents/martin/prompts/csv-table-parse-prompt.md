# Prompt: CSV table parse with the gate kept in (Martin)

[Martin overview](../README.md) | [All Martin prompts](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use this copy-ready prompt when you want a CSV summarised with totals, outliers and missing cells flagged from a CSV file sent to Martin without surrendering the approval decision.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a CSV file sent to Martin
- Deliverable: a CSV summarised with totals, outliers and missing cells flagged
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: row count and column totals recomputed independently

## Steps

1. Replace every bracket before sending; a prompt with brackets left in is an instruction to guess.
2. Send the prompt below through your normal Martin channel.
3. Read the proposal against a CSV file sent to Martin yourself; verify row count and column totals recomputed independently.
4. Approve, edit or reject explicitly; silence is not approval.
5. File the confirmation and note whether silent row drops changing the totals was avoided or merely lucky.

## Prompt

```text
Help me with CSV table parse. Source: a CSV file sent to Martin. I need a CSV summarised with totals, outliers and missing cells flagged by [date and time zone]. Constraints: [budget ceiling], [who may be contacted], and ask me before anything is sent, booked, paid, shared or changed. Mark anything you cannot verify as NOT VERIFIED instead of guessing. Show me the exact action you propose, then wait for my approval. When done, send confirmation I can check: row count and column totals recomputed independently.
```

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For CSV table parse specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is silent row drops changing the totals. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Row count and column totals recomputed independently.
- The deliverable itself (a CSV summarised with totals, outliers and missing cells flagged) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Contact texting/calling requires phone-number connection and iOS contact sync; no Android app was found.
- Key background features (wake-up calls, digest, Cc-to-schedule, proactive drafts) are Pro features.
- Secondary reporting of a January 2026 founder pivot, with the site/app still selling plans, has no official status notice and is NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Martin overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)

## Copy-ready prompt

```text
Help me with csv table parse prompt.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
