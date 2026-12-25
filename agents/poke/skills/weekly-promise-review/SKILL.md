---
name: poke-weekly-promise-review
description: "Review promises you made in sent mail so commitments do not silently expire. Use with Poke when this exact situation recurs."
---

# Poke — Weekly Promise Review

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Review promises you made in sent mail so commitments do not silently expire.

## Inputs to provide

- sent mail window
- promise extraction rules
- review day

## Steps

1. Extract commitments with dates from sent mail.
2. Rank by deadline and consequence.
3. Draft completion or renegotiation messages for approval.
4. Close promises explicitly when kept.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Promise list with closure states. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Messaging-channel availability depends on platform rules and country; availability of a specific channel in your country is NOT VERIFIED here.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Review promises you made in sent mail so commitments do not silently expire.

- **Input — Sent mail window:** the next 14 days only, then review.
- **Input — Promise extraction rules:** alert only, no draft or booking, until the first week proves precision.
- **Input — Review day:** the narrow version covering Sam Okafor's items only, widened later if it works.

Run: Poke works the method in order — extract commitments with dates from sent mail; then rank by deadline and consequence; then draft completion or renegotiation messages for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): promise list with closure states. In this scenario that arrives as the exact draft text plus who it goes to and what decision it asks for, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Extract commitments with dates from sent mail" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of weekly promise review.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; in weekly promise review specifically, compare the result with the evidence expected (promise list with closure states) and treat any mismatch as this failure.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; here that means pausing weekly promise review and confirming sent mail window with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: promise list with closure states.
- [ ] Inputs actually used were the ones named (sent mail window; promise extraction rules; review day) — nothing extra was pulled in.
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for weekly promise review, against sent mail window).
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for weekly promise review, against sent mail window).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
- [ ] Uncertain, skipped or guessed items in weekly promise review are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there — in weekly promise review this protects promise list with closure states.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Skill-specific boundary for weekly promise review: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.

## Capability grounding and NOT VERIFIED

Documented basis: web search, tables/charts and PDF generation/editing per release notes (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Poke
- [Poke overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
