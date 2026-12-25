---
name: privacy-boundary-setting
description: "Privacy Boundary Setting skill."
---

# Poke — Privacy Boundary Setting

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Decide what Poke may read, summarise, and never touch, account by account.

## When to use it

Use this skill when: decide what Poke may read, summarise, and never touch, account by account.

## Inputs to give Poke

Accounts, sensitivity per account, banned topics

## Method

1. Rank accounts by sensitivity.
2. Connect least sensitive first.
3. Ban topics explicitly, not by implication.
4. Review boundaries after life changes.

## Guardrail

Connecting everything on day one removes your ability to learn safely.

## Done when

Access proportional to proven value.

## Copy-ready starter

```text
Help me with: privacy boundary setting. Inputs: Accounts, sensitivity per account, banned topics. Ask me before spending, sending, or booking anything. Report back with: access proportional to proven value.
```

## Worked example

Illustrative scenario (invented details): reviewing who and what can reach a shared workspace before a new collaborator joins. The job: Decide what Poke may read, summarise, and never touch, account by account.

- **Input — Accounts:** one connected account, read-only to start.
- **Input — Sensitivity per account:** one connected account, read-only to start (for sensitivity per account specifically, re-checked at run time).
- **Input — Banned topics:** 'Marina Dental' plus the two named competitors, public sources only.

Run: Poke works the method in order — rank accounts by sensitivity; then connect least sensitive first; then ban topics explicitly, not by implication. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): access proportional to proven value. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: connecting everything on day one removes your ability to learn safely. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Rank accounts by sensitivity" goes wrong in that the ranking step buries the one item that mattered because its signal was phrased differently from the rest. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of privacy boundary setting.
- **Failure:** A dormant connection or old session stays live after the work it was for has ended. **Recovery:** keep a register of connections with dates, and revoke anything unused at each review; for privacy boundary setting, re-check accounts against the source before re-running.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; in privacy boundary setting specifically, compare the result with the evidence expected (access proportional to proven value) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: access proportional to proven value.
- [ ] Inputs actually used were the ones named (Accounts; sensitivity per account; banned topics) — nothing extra was pulled in.
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for privacy boundary setting, against accounts).
- [ ] List active connections/sessions in the service itself and match them against your register (for privacy boundary setting, against accounts).
- [ ] Boundary held: connecting everything on day one removes your ability to learn safely.
- [ ] Uncertain, skipped or guessed items in privacy boundary setting are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using — in privacy boundary setting this protects access proportional to proven value.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Skill-specific boundary for privacy boundary setting: connecting everything on day one removes your ability to learn safely.

## Capability grounding and NOT VERIFIED

This skill relies on custom integrations/automations through Poke Kitchen / Recipes, with MCP use documented, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
