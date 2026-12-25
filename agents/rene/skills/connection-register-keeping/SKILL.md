---
name: connection-register-keeping
description: "Connection Register Keeping skill."
---

# Connection Register Keeping

[Rene overview](../../README.md) | [Skills](../README.md)

Maintain the register of every connected account and health category, its scope, and how to revoke it, reviewed monthly.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Maintain the register of every connected account and health category, its scope, and how to revoke it, reviewed monthly. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Share the minimum categories for the stated purpose
2. Record purpose and review date per category
3. Use scheduling conclusions, not raw detail, in messages
4. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A consent register entry with purpose and review date. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Connection Register Keeping: Maintain the register of every connected account and health category, its scope, and how to revoke it, reviewed monthly. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Maintain the register of every connected account and health category, its scope, and how to revoke it, reviewed monthly.

- **Input — Categories shared:** the current, dated version from Helios Labs, not last month's copy.
- **Input — Purpose per category:** the narrow version covering Jonas Weber's items only, widened later if it works.
- **Input — Review date:** the next 14 days only, then review.

Run: Rene works the method in order — share the minimum categories for the stated purpose; then record purpose and review date per category; then use scheduling conclusions, not raw detail, in messages. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a consent register entry with purpose and review date. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Share the minimum categories for the stated purpose" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of connection register keeping.
- **Failure:** Sharing every category because setup offered it, long after the purpose changed. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for connection register keeping, against categories shared.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; here that means pausing connection register keeping and confirming categories shared with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a consent register entry with purpose and review date.
- [ ] Inputs actually used were the ones named (categories shared; purpose per category; review date) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for connection register keeping, against categories shared).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for connection register keeping, against categories shared).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in connection register keeping are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents — in connection register keeping this protects a consent register entry with purpose and review date.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Skill-specific boundary for connection register keeping: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents Apple Health categories you choose to share (sleep, steps, workouts, heart rate); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
