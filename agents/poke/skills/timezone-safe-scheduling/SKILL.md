---
name: timezone-safe-scheduling
description: "Timezone Safe Scheduling skill."
---

# Poke — Timezone-Safe Scheduling

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Schedule across timezones with explicit zone names in every confirmation.

## When to use it

Use this skill when: schedule across timezones with explicit zone names in every confirmation.

## Inputs to give Poke

Cities involved, preferred zone for display

## Method

1. Always state zone abbreviation and city.
2. Ask Poke to show both zones in readbacks.
3. Watch daylight-saving transition weeks.
4. Put the zone in the event title for critical calls.

## Guardrail

UTC offsets change; city names stay meaningful.

## Done when

Meetings nobody joins an hour late.

## Copy-ready starter

```text
Help me with: timezone-safe scheduling. Inputs: Cities involved, preferred zone for display. Ask me before spending, sending, or booking anything. Report back with: meetings nobody joins an hour late.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Schedule across timezones with explicit zone names in every confirmation.

- **Input — Cities involved:** the narrow version covering Priya Nair's items only, widened later if it works.
- **Input — Preferred zone for display:** the narrow version covering Jonas Weber's items only, widened later if it works.

Run: Poke works the method in order — always state zone abbreviation and city; then ask Poke to show both zones in readbacks; then watch daylight-saving transition weeks. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): meetings nobody joins an hour late. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: uTC offsets change; city names stay meaningful. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Ask Poke to show both zones in readbacks" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of timezone-safe scheduling.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; for timezone-safe scheduling, re-check cities involved against the source before re-running.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; here that means pausing timezone-safe scheduling and confirming cities involved with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: meetings nobody joins an hour late.
- [ ] Inputs actually used were the ones named (Cities involved; preferred zone for display) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for timezone-safe scheduling, against cities involved).
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for timezone-safe scheduling, against cities involved).
- [ ] Boundary held: uTC offsets change; city names stay meaningful.
- [ ] Uncertain, skipped or guessed items in timezone-safe scheduling are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in timezone-safe scheduling this protects meetings nobody joins an hour late.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for timezone-safe scheduling: uTC offsets change; city names stay meaningful.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents email and calendar management across Google and Microsoft accounts; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
