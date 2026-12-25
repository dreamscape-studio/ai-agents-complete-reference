---
name: poke-reference-code-readback
description: "Get reference codes, amounts, and dates read back character by character before acting on them. Use with Poke when this exact situation recurs."
---

# Poke — Reference Code Readback

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Get reference codes, amounts, and dates read back character by character before acting on them.

## Inputs to provide

- code or amount
- source message
- action it enables

## Steps

1. Quote the source line containing the code.
2. Read it back grouped for verification.
3. Compare against the original yourself.
4. Act only after an exact match.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Readback matched against source. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Whether a named third-party integration is available in your account, and its exact permission scopes, is NOT VERIFIED unless shown in your own Poke settings.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Get reference codes, amounts, and dates read back character by character before acting on them.

- **Input — Code or amount:** a ceiling of $120 including fees and top-ups.
- **Input — Source message:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Action it enables:** alert only, no draft or booking, until the first week proves precision.

Run: Poke works the method in order — quote the source line containing the code; then read it back grouped for verification; then compare against the original yourself. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): readback matched against source. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read it back grouped for verification" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of reference code readback.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; here that means pausing reference code readback and confirming code or amount with the owner before continuing.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; for reference code readback, re-check code or amount against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: readback matched against source.
- [ ] Inputs actually used were the ones named (code or amount; source message; action it enables) — nothing extra was pulled in.
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for reference code readback, against code or amount).
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for reference code readback, against code or amount).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
- [ ] Uncertain, skipped or guessed items in reference code readback are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised — in reference code readback this protects readback matched against source.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Skill-specific boundary for reference code readback: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents messaging-native delegation with inbox/calendar watching and proactive messages; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: no secrets in chat — passwords, one-time codes, full card numbers and recovery keys never enter a conversation. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Poke
- [Poke overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
