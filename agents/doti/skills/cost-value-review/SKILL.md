---
name: doti-cost-value-review
description: "Cost Value Review with Doti, the texting AI assistant. Use when: You are deciding whether Doti earns its starting price."
---

# Cost Value Review (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You are deciding whether Doti earns its starting price.

## Steps
1. Total monthly minutes saved from your log; value them at your real rate.
2. Subtract error costs: redos, wrong bookings, time spent reviewing.
3. Compare against $200 plus tax, not the trial's zero.
4. If value is marginal, cut connections and routines to the few that pay, or leave.

## Guardrail
Sunk trial effort is not value. Only recurring saved time counts.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Watch this for me: you are deciding whether Doti earns its starting price. Ceiling is $120 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Thursday 09 September at 14:00."

**Run.** For you are deciding whether Doti earns its starting price, Doti works the skill in order: (1) Total monthly minutes saved from your log; value them at your real rate; (2) Subtract error costs: redos, wrong bookings, time spent reviewing; (3) Compare against $200 plus tax, not the trial's zero; (4) If value is marginal, cut connections and routines to the few that pay, or leave. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $120 with fees shown separately, plus the source link or receipt, tied to this job (you are deciding whether Doti earns its starting price), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Sunk trial effort is not value. Only recurring saved time counts — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A 'free' tier quietly converts to paid because the trial end was never recorded.** Recovery: Record trial end and cancel-by dates at sign-up; alert before conversion, not after the charge.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in cost value review (doti), that means 'you are deciding whether Doti earns its starting price' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm the cancel/renewal date is recorded where you will see it before it passes.
- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Evidence for cost value review (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Total monthly minutes saved from your log; value them at your real rate.
- [ ] The approval gate held: nothing in cost value review (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.
- Doti-specific, applied to cost value review (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For cost value review (doti) (you are deciding whether Doti earns its starting price), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
