---
name: simular-sai-meeting-action-tracking
description: "Track meeting actions across notes, tickets, and chat into one register with owners. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Meeting Action Tracking

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Track meeting actions across notes, tickets, and chat into one register with owners.

## Inputs to provide

- meeting notes
- ticket system
- action register
- cadence

## Steps

1. Extract actions with owners and dates quoted.
2. Match against tickets to avoid duplicates.
3. Chase owners with drafted messages for approval.
4. Report ageing actions weekly.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Action register with ageing. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Credit expiry, rollover, top-up unit price and per-minute computer rates are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Track meeting actions across notes, tickets, and chat into one register with owners.

- **Input — Meeting notes:** the current, dated version from Helios Labs, not last month's copy.
- **Input — Ticket system:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Action register:** alert only, no draft or booking, until the first week proves precision.
- **Input — Cadence:** every Monday 09:00, plus a manual run on request.

Run: Simular Sai works the method in order — extract actions with owners and dates quoted; then match against tickets to avoid duplicates; then chase owners with drafted messages for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): action register with ageing. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Extract actions with owners and dates quoted" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of meeting action tracking.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; for meeting action tracking, re-check meeting notes against the source before re-running.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; here that means pausing meeting action tracking and confirming meeting notes with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: action register with ageing.
- [ ] Inputs actually used were the ones named (meeting notes; ticket system; action register) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for meeting action tracking, against meeting notes).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for meeting action tracking, against meeting notes).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in meeting action tracking are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in meeting action tracking this protects action register with ageing.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for meeting action tracking: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents Routines — a sentence plus a cadence, with proven one-off tasks set recurring in one click; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: which plans include own-API-key, open-weight or on-prem model options is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
