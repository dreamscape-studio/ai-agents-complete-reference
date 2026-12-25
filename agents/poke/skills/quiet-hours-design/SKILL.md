---
name: quiet-hours-design
description: "Quiet Hours Design skill."
---

# Poke — Quiet Hours Design

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Define when proactive messages may arrive so watching help does not become night-time noise.

## When to use it

Use this skill when: define when proactive messages may arrive so watching help does not become night-time noise.

## Inputs to give Poke

Sleep window, work focus blocks, true emergencies list

## Method

1. Set a nightly quiet window with timezone.
2. List the only events allowed to break it.
3. Ask for a morning catch-up digest instead.
4. Review breaches weekly and tighten.

## Guardrail

A calendar change is not automatically an emergency; define emergency in writing.

## Done when

Quiet hours Poke repeats back correctly.

## Copy-ready starter

```text
Help me with: quiet hours design. Inputs: Sleep window, work focus blocks, true emergencies list. Ask me before spending, sending, or booking anything. Report back with: quiet hours Poke repeats back correctly.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Define when proactive messages may arrive so watching help does not become night-time noise.

- **Input — Sleep window:** weekdays at 08:30, silent at weekends.
- **Input — Work focus blocks:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — True emergencies list:** the current list of 14 items, frozen at the start of the run.

Run: Poke works the method in order — set a nightly quiet window with timezone; then list the only events allowed to break it; then ask for a morning catch-up digest instead. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): quiet hours Poke repeats back correctly. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: a calendar change is not automatically an emergency; define emergency in writing. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; here that means pausing quiet hours design and confirming sleep window with the owner before continuing.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in quiet hours design specifically, compare the result with the evidence expected (quiet hours Poke repeats back correctly) and treat any mismatch as this failure.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; in quiet hours design specifically, compare the result with the evidence expected (quiet hours Poke repeats back correctly) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: quiet hours Poke repeats back correctly.
- [ ] Inputs actually used were the ones named (Sleep window; work focus blocks; true emergencies list) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for quiet hours design, against sleep window).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for quiet hours design, against sleep window).
- [ ] Boundary held: a calendar change is not automatically an emergency; define emergency in writing.
- [ ] Uncertain, skipped or guessed items in quiet hours design are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in quiet hours design this protects quiet hours Poke repeats back correctly.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for quiet hours design: a calendar change is not automatically an emergency; define emergency in writing.

## Capability grounding and NOT VERIFIED

Documented basis: reminders and scheduled/background automations (Recipes) (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
