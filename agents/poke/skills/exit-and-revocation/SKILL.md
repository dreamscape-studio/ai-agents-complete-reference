---
name: exit-and-revocation
description: "Exit And Revocation skill."
---

# Poke — Exit and Revocation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Leave Poke cleanly: export, revoke, cancel, delete, confirm.

## When to use it

Use this skill when: leave Poke cleanly: export, revoke, cancel, delete, confirm.

## Inputs to give Poke

Connection register, open tasks, subscription state

## Method

1. Export rules, watches, confirmations.
2. Revoke each connected account.
3. Cancel subscription, confirm no renewal.
4. Request data deletion where offered.

## Guardrail

Exit steps you rehearse monthly take minutes when needed.

## Done when

A clean, confirmed departure.

## Copy-ready starter

```text
Help me with: exit and revocation. Inputs: Connection register, open tasks, subscription state. Ask me before spending, sending, or booking anything. Report back with: a clean, confirmed departure.
```

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Leave Poke cleanly: export, revoke, cancel, delete, confirm.

- **Input — Connection register:** the current list of 8 items, frozen at the start of the run.
- **Input — Open tasks:** the current, dated version from Helios Labs, not last month's copy.
- **Input — Subscription state:** the current paid plan; entitlements checked in the account, not assumed.

Run: Poke works the method in order — export rules, watches, confirmations; then revoke each connected account; then cancel subscription, confirm no renewal. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a clean, confirmed departure. In this scenario that arrives as a before/after list of connections and scopes, with dormant items flagged, dated and checkable against the source in under a minute.

Boundary in play: exit steps you rehearse monthly take minutes when needed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Export rules, watches, confirmations" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of exit and revocation.
- **Failure:** A dormant connection or old session stays live after the work it was for has ended. **Recovery:** keep a register of connections with dates, and revoke anything unused at each review; for exit and revocation, re-check connection register against the source before re-running.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; in exit and revocation specifically, compare the result with the evidence expected (a clean, confirmed departure) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: a clean, confirmed departure.
- [ ] Inputs actually used were the ones named (Connection register; open tasks; subscription state) — nothing extra was pulled in.
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for exit and revocation, against connection register).
- [ ] Open an exported file and confirm it contains the records you would need if the service vanished (for exit and revocation, against connection register).
- [ ] Boundary held: exit steps you rehearse monthly take minutes when needed.
- [ ] Uncertain, skipped or guessed items in exit and revocation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own register of what is connected and your own copies of critical records, so exit is always possible — in exit and revocation this protects a clean, confirmed departure.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Skill-specific boundary for exit and revocation: exit steps you rehearse monthly take minutes when needed.

## Capability grounding and NOT VERIFIED

Documented basis: messaging-native delegation with inbox/calendar watching and proactive messages (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
