# Label Backlog Proposal — Martin prompt

[Martin overview](../README.md) | [All Martin prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## Purpose
Apply Gmail labels safely. Written for Martin's documented surfaces (inbox, calendar, to-dos, reminders, notes, research, contact texting or calling after setup, and Pro proactive features where noted). If a feature is plan-gated, the prompt still works as a manual request; confirm entitlement in official sources.

## Prompt
```text
Propose labels for [account] mail older than [days] using only: Action, Waiting, Receipts, Travel, Reference. Show counts and three samples per label before applying anything.
```

## Tuning notes
- Approve the rule on samples before the backlog moves.
- Replace every bracket before sending; a prompt with brackets left in is an instruction to guess.
- Keep the approval gate in the prompt even when you trust Martin; gates are cheapest before the send, booking or calendar change.

## Check the result
- Evidence matches the request: named account, dates with timezone, recipients and totals where relevant.
- Anything Martin could not verify is marked NOT VERIFIED rather than smoothed over.
- Nothing was sent, spent or moved beyond the approval in the prompt.

## Copy-ready prompt

```text
Help me with label backlog proposal.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
