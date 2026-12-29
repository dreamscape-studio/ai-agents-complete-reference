# Prompt: PDF schedule extract with the gate kept in (Ohai)

[Ohai overview](../README.md) | [All Ohai prompts](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use this copy-ready prompt when you want a term schedule PDF converted into calendar entries from a PDF upload without surrendering the approval decision.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a PDF upload
- Deliverable: a term schedule PDF converted into calendar entries
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: entry count matches the PDF's dated rows

## Steps

1. Replace every bracket before sending; a prompt with brackets left in is an instruction to guess.
2. Send the prompt below through your normal Ohai channel.
3. Read the proposal against a PDF upload yourself; verify entry count matches the PDF's dated rows.
4. Approve, edit or reject explicitly; silence is not approval.
5. File the confirmation and note whether recurring entries created for one-off dates was avoided or merely lucky.

## Prompt

```text
Help me with PDF schedule extract. Source: a PDF upload. I need a term schedule PDF converted into calendar entries by [date and time zone]. Constraints: [budget ceiling], [who may be contacted], and ask me before anything is sent, booked, paid, shared or changed. Mark anything you cannot verify as NOT VERIFIED instead of guessing. Show me the exact action you propose, then wait for my approval. When done, send confirmation I can check: entry count matches the PDF's dated rows.
```

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For PDF schedule extract specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is recurring entries created for one-off dates. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Entry count matches the PDF's dated rows.
- The deliverable itself (a term schedule PDF converted into calendar entries) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Direct inbox scanning scope beyond forwarding/upload is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Ohai overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)

## Copy-ready prompt

```text
Help me with pdf schedule extract prompt.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
