---
name: kitchen-integration-scoping
description: "Kitchen Integration Scoping skill."
---

# Poke — Kitchen Integration Scoping

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Scope a custom integration through Poke Kitchen/Recipes with least-privilege access and a kill switch.

## When to use it

Use this skill when: scope a custom integration through Poke Kitchen/Recipes with least-privilege access and a kill switch.

## Inputs to give Poke

Service to connect, data needed, write actions if any

## Method

1. Start read-only.
2. Name the exact fields needed.
3. Write the revocation steps before connecting.
4. Test with harmless data first.

## Guardrail

Custom integrations inherit your account's power; scope is safety. Availability of specific Kitchen features: NOT VERIFIED here.

## Done when

Integrations you can switch off in minutes.

## Copy-ready starter

```text
Help me with: kitchen integration scoping. Inputs: Service to connect, data needed, write actions if any. Ask me before spending, sending, or booking anything. Report back with: integrations you can switch off in minutes.
```

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Scope a custom integration through Poke Kitchen/Recipes with least-privilege access and a kill switch.

- **Input — Service to connect:** the narrow version covering Jonas Weber's items only, widened later if it works.
- **Input — Data needed:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Write actions if any:** alert only, no draft or booking, until the first week proves precision.

Run: Poke works the method in order — start read-only; then name the exact fields needed; then write the revocation steps before connecting. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): integrations you can switch off in minutes. In this scenario that arrives as a before/after list of connections and scopes, with dormant items flagged, dated and checkable against the source in under a minute.

Boundary in play: custom integrations inherit your account's power; scope is safety. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Start read-only" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of kitchen integration scoping.
- **Failure:** Export or exit is assumed possible but the data comes out incomplete or in an unusable form. **Recovery:** run the export before you depend on it and open the result to confirm it is complete and readable; here that means pausing kitchen integration scoping and confirming service to connect with the owner before continuing.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; here that means pausing kitchen integration scoping and confirming service to connect with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: integrations you can switch off in minutes.
- [ ] Inputs actually used were the ones named (Service to connect; data needed; write actions if any) — nothing extra was pulled in.
- [ ] Open an exported file and confirm it contains the records you would need if the service vanished (for kitchen integration scoping, against service to connect).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for kitchen integration scoping, against service to connect).
- [ ] Boundary held: custom integrations inherit your account's power; scope is safety.
- [ ] Uncertain, skipped or guessed items in kitchen integration scoping are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own register of what is connected and your own copies of critical records, so exit is always possible — in kitchen integration scoping this protects integrations you can switch off in minutes.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Skill-specific boundary for kitchen integration scoping: custom integrations inherit your account's power; scope is safety.

## Capability grounding and NOT VERIFIED

Documented basis: Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
