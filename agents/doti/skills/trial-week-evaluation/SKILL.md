---
name: doti-trial-week-evaluation
description: "Trial Week Evaluation with Doti, the texting AI assistant. Use when: The 7-day free trial is running and a $200/month decision looms."
---

# Trial Week Evaluation (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
The 7-day free trial is running and a $200/month decision looms.

## Steps
1. Log every delegated task: minutes saved, errors, redos.
2. Test each documented strength once: research, routine, inbox, calendar, web form.
3. Ask support what the starting plan includes and whether usage is capped.
4. Decide with the log, not the novelty. Confirm tax and renewal terms at checkout.

## Guardrail
Quotas and higher tiers are NOT VERIFIED publicly. Get answers before paying.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Watch this for me: the 7-day free trial is running and a $200/month decision looms. Ceiling is $75 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Friday 13 August, before 18:00."

**Run.** For the 7-day free trial is running and a $200/month decision looms, Doti works the skill in order: (1) Log every delegated task: minutes saved, errors, redos; (2) Test each documented strength once: research, routine, inbox, calendar, web form; (3) Ask support what the starting plan includes and whether usage is capped; (4) Decide with the log, not the novelty. Confirm tax and renewal terms at checkout. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $75 with fees shown separately, plus the source link or receipt, tied to this job (the 7-day free trial is running and a $200/month decision looms), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Quotas and higher tiers are NOT VERIFIED publicly. Get answers before paying — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in trial week evaluation (doti), that means 'the 7-day free trial is running and a $200/month decision looms' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm the cancel/renewal date is recorded where you will see it before it passes.
- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Evidence for trial week evaluation (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Log every delegated task: minutes saved, errors, redos.
- [ ] The approval gate held: nothing in trial week evaluation (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.
- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Doti-specific, applied to trial week evaluation (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.

## Capability grounding

For trial week evaluation (doti) (the 7-day free trial is running and a $200/month decision looms), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
