---
name: poke-travel-document-readiness
description: "Check travel documents are valid and present well before departure, from confirmations and your own records. Use with Poke when this exact situation recurs."
---

# Poke — Travel Document Readiness

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Check travel documents are valid and present well before departure, from confirmations and your own records.

## Inputs to provide

- passport and visa expiry you supply
- trip dates
- document checklist

## Steps

1. Compare expiry dates you supply against trip dates and entry rules you verify.
2. Remind at ninety and thirty days if renewal is needed.
3. List documents to carry per trip.
4. Never store document numbers in chat.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Readiness checklist with dates checked. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ownership changed via the Cognition acquisition reported in July 2026; long-term product direction is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a family visit booked around a fixed event, with one traveller arriving a day after the others. The job: Check travel documents are valid and present well before departure, from confirmations and your own records.

- **Input — Passport and visa expiry you supply:** expires after 30 days unless explicitly renewed.
- **Input — Trip dates:** every Monday 09:00, plus a manual run on request.
- **Input — Document checklist:** the Alder & Co. document dated 2026-12-18.

Run: Poke works the method in order — compare expiry dates you supply against trip dates and entry rules you verify; then remind at ninety and thirty days if renewal is needed; then list documents to carry per trip. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): readiness checklist with dates checked. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare expiry dates you supply against trip dates and entry rules you verify" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of travel document readiness.
- **Failure:** A plan assumes a connection, check-in window or transfer that the actual booking does not allow. **Recovery:** rebuild the timeline from the confirmation documents, not from the summary, and flag any gap under the safe minimum; for travel document readiness, re-check passport and visa expiry you supply against the source before re-running.
- **Failure:** A change to one leg silently invalidates the hotel, ride or meeting anchored to the old time. **Recovery:** list everything anchored to the changed time and re-confirm each anchor explicitly; here that means pausing travel document readiness and confirming passport and visa expiry you supply with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: readiness checklist with dates checked.
- [ ] Inputs actually used were the ones named (passport and visa expiry you supply; trip dates; document checklist) — nothing extra was pulled in.
- [ ] Check that every anchored item (ride, hotel, meeting) still fits the final arrival/departure times (for travel document readiness, against passport and visa expiry you supply).
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for travel document readiness, against passport and visa expiry you supply).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
- [ ] Uncertain, skipped or guessed items in travel document readiness are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you — in travel document readiness this protects readiness checklist with dates checked.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown.
- Skill-specific boundary for travel document readiness: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.

## Capability grounding and NOT VERIFIED

This skill relies on web search, tables/charts and PDF generation/editing per release notes, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Poke
- [Poke overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
