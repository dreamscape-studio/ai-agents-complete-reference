---
name: poke-calendar-invite-forensics
description: "Investigate a suspicious or confusing calendar invite before accepting it. Use with Poke when this exact situation recurs."
---

# Poke — Calendar Invite Forensics

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Investigate a suspicious or confusing calendar invite before accepting it.

## Inputs to provide

- invite details
- organiser history
- expected attendees

## Steps

1. Compare organiser and attendees against known contacts.
2. Check time, timezone and location for inconsistencies.
3. Draft a clarification message for approval.
4. Decline with a reason if it cannot be verified.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Forensic notes and the approved reply. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ultra is $199/month in the dated snapshot and human-task expenses and top-ups can add cost beyond the plan price; annual prices were NOT VERIFIED on the official pricing page checked.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Investigate a suspicious or confusing calendar invite before accepting it.

- **Input — Invite details:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Organiser history:** the last four weeks of records, treated as background, not proof.
- **Input — Expected attendees:** Lena Fischer at Northwind Studio, reached through the address/number already on file.

Run: Poke works the method in order — compare organiser and attendees against known contacts; then check time, timezone and location for inconsistencies; then draft a clarification message for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): forensic notes and the approved reply. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare organiser and attendees against known contacts" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of calendar invite forensics.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; here that means pausing calendar invite forensics and confirming invite details with the owner before continuing.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in calendar invite forensics specifically, compare the result with the evidence expected (forensic notes and the approved reply) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: forensic notes and the approved reply.
- [ ] Inputs actually used were the ones named (invite details; organiser history; expected attendees) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for calendar invite forensics, against invite details).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for calendar invite forensics, against invite details).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
- [ ] Uncertain, skipped or guessed items in calendar invite forensics are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in calendar invite forensics this protects forensic notes and the approved reply.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for calendar invite forensics: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.

## Capability grounding and NOT VERIFIED

This skill relies on email and calendar management across Google and Microsoft accounts, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Poke
- [Poke overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
