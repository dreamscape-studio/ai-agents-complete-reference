---
name: poke-chase-escalation-ladder
description: "Escalate unanswered mail through a ladder of tone and channel with hard stops. Use with Poke when this exact situation recurs."
---

# Poke — Chase Escalation Ladder

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Escalate unanswered mail through a ladder of tone and channel with hard stops.

## Inputs to provide

- thread
- wait times per rung
- final escalation step

## Steps

1. Draft rung one as a gentle reminder.
2. Wait the stated interval before rung two with a deadline.
3. Make rung three a decision request with a date.
4. Stop entirely after rung three unless you restart it.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Ladder drafts with send dates you approved. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ownership changed via the Cognition acquisition reported in July 2026; long-term product direction is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Escalate unanswered mail through a ladder of tone and channel with hard stops.

- **Input — Thread:** the existing thread with the named participants; no new group created.
- **Input — Wait times per rung:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Final escalation step:** only the category already shared; no new category without asking.

Run: Poke works the method in order — draft rung one as a gentle reminder; then wait the stated interval before rung two with a deadline; then make rung three a decision request with a date. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): ladder drafts with send dates you approved. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft rung one as a gentle reminder" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of chase escalation ladder.
- **Failure:** A chase escalates too fast and damages a relationship that a slower cadence would have kept. **Recovery:** set the cadence and the escalation ceiling in advance, and stop the sequence the moment a reply arrives; in chase escalation ladder specifically, compare the result with the evidence expected (ladder drafts with send dates you approved) and treat any mismatch as this failure.
- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; in chase escalation ladder specifically, compare the result with the evidence expected (ladder drafts with send dates you approved) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: ladder drafts with send dates you approved.
- [ ] Inputs actually used were the ones named (thread; wait times per rung; final escalation step) — nothing extra was pulled in.
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for chase escalation ladder, against thread).
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for chase escalation ladder, against thread).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
- [ ] Uncertain, skipped or guessed items in chase escalation ladder are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised — in chase escalation ladder this protects ladder drafts with send dates you approved.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Skill-specific boundary for chase escalation ladder: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.

## Capability grounding and NOT VERIFIED

Documented basis: email and calendar management across Google and Microsoft accounts (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Poke
- [Poke overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
