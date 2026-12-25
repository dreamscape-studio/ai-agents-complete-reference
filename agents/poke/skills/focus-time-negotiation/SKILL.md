---
name: poke-focus-time-negotiation
description: "Negotiate meeting times that protect focus blocks without sounding obstructive. Use with Poke when this exact situation recurs."
---

# Poke — Focus Time Negotiation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Negotiate meeting times that protect focus blocks without sounding obstructive.

## Inputs to provide

- focus blocks
- meeting length options
- decline wording

## Steps

1. Offer real alternative slots from your calendar.
2. State the constraint briefly without over-explaining.
3. Hold every send for approval.
4. Track acceptance rate of alternatives monthly.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Approved negotiation drafts and acceptance log. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ownership changed via the Cognition acquisition reported in July 2026; long-term product direction is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Negotiate meeting times that protect focus blocks without sounding obstructive.

- **Input — Focus blocks:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Meeting length options:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Decline wording:** short bullet list, plain language, no jargon, decisions first.

Run: Poke works the method in order — offer real alternative slots from your calendar; then state the constraint briefly without over-explaining; then hold every send for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): approved negotiation drafts and acceptance log. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Offer real alternative slots from your calendar" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of focus time negotiation.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; here that means pausing focus time negotiation and confirming focus blocks with the owner before continuing.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; for focus time negotiation, re-check focus blocks against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: approved negotiation drafts and acceptance log.
- [ ] Inputs actually used were the ones named (focus blocks; meeting length options; decline wording) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for focus time negotiation, against focus blocks).
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for focus time negotiation, against focus blocks).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
- [ ] Uncertain, skipped or guessed items in focus time negotiation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in focus time negotiation this protects approved negotiation drafts and acceptance log.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for focus time negotiation: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.

## Capability grounding and NOT VERIFIED

Documented basis: email and calendar management across Google and Microsoft accounts (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Poke
- [Poke overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
