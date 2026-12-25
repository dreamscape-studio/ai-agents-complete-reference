---
name: account-connection-sequencing
description: "Account Connection Sequencing skill."
---

# Poke — Account Connection Sequencing

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Connect accounts in risk order: calendar, then email, then work apps, payments last if ever.

## When to use it

Use this skill when: connect accounts in risk order: calendar, then email, then work apps, payments last if ever.

## Inputs to give Poke

Accounts to connect, sensitivity ranking

## Method

1. One account at a time, days apart.
2. Harmless test task per connection.
3. Record scope and revocation path.
4. Widen scope only after clean behaviour.

## Guardrail

OAuth flows only; never share passwords in chat.

## Done when

Access earned in stages.

## Copy-ready starter

```text
Help me with: account connection sequencing. Inputs: Accounts to connect, sensitivity ranking. Ask me before spending, sending, or booking anything. Report back with: access earned in stages.
```

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Connect accounts in risk order: calendar, then email, then work apps, payments last if ever.

- **Input — Accounts to connect:** one connected account, read-only to start.
- **Input — Sensitivity ranking:** as written in the brief, with anything missing flagged rather than assumed.

Run: Poke works the method in order — one account at a time, days apart; then harmless test task per connection; then record scope and revocation path. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): access earned in stages. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: oAuth flows only; never share passwords in chat. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Harmless test task per connection" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of account connection sequencing.
- **Failure:** Export or exit is assumed possible but the data comes out incomplete or in an unusable form. **Recovery:** run the export before you depend on it and open the result to confirm it is complete and readable; for account connection sequencing, re-check accounts to connect against the source before re-running.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; for account connection sequencing, re-check accounts to connect against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: access earned in stages.
- [ ] Inputs actually used were the ones named (Accounts to connect; sensitivity ranking) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for account connection sequencing, against accounts to connect).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for account connection sequencing, against accounts to connect).
- [ ] Boundary held: oAuth flows only; never share passwords in chat.
- [ ] Uncertain, skipped or guessed items in account connection sequencing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents — in account connection sequencing this protects access earned in stages.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Skill-specific boundary for account connection sequencing: oAuth flows only; never share passwords in chat.

## Capability grounding and NOT VERIFIED

Documented basis: custom integrations/automations through Poke Kitchen / Recipes, with MCP use documented (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
