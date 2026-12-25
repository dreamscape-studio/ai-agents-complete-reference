---
name: rene-routine-change-management
description: "Change an established routine gradually with trial periods and adherence checks. Use with Rene when this exact situation recurs."
---

# Rene — Routine Change Management

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Change an established routine gradually with trial periods and adherence checks.

## Inputs to provide

- current routine
- target change
- trial length
- adherence measure

## Steps

1. Change one element at a time.
2. Trial for two weeks.
3. Measure adherence honestly.
4. Keep, adjust, or revert by data.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Routine change log. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Terms describe Rene as new/experimental; features may change or be removed, and availability varies by platform, plan, region, device permissions and connected accounts.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): three background automations competing for the same allowance in a busy week. The job: Change an established routine gradually with trial periods and adherence checks.

- **Input — Current routine:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Target change:** the narrow version covering Priya Nair's items only, widened later if it works.
- **Input — Trial length:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Adherence measure:** the narrow version covering Omar Haddad's items only, widened later if it works.

Run: Rene works the method in order — change one element at a time; then trial for two weeks; then measure adherence honestly. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): routine change log. In this scenario that arrives as a firing log for the first week: trigger, item, action taken, true or false positive, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A trigger fires on look-alike events and produces noise until the user stops reading the alerts. **Recovery:** tighten the trigger wording with a negative example, and audit the first week of firings before trusting it; for routine change management, re-check current routine against the source before re-running.
- **Failure:** An automation keeps running through holidays, travel or a changed situation because nobody paused it. **Recovery:** set pause dates and a resume checklist when the automation is created, not when it misfires; in routine change management specifically, compare the result with the evidence expected (routine change log) and treat any mismatch as this failure.
- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; for routine change management, re-check current routine against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: routine change log.
- [ ] Inputs actually used were the ones named (current routine; target change; trial length) — nothing extra was pulled in.
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for routine change management, against current routine).
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for routine change management, against current routine).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in routine change management are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off — in routine change management this protects routine change log.
- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Skill-specific boundary for routine change management: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
