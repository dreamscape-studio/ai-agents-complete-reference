---
name: doti-routine-design
description: "Routine Design with Doti, the texting AI assistant. Use when: You want Doti to do something on a schedule, like a morning briefing."
---

# Routine Design (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You want Doti to do something on a schedule, like a morning briefing.

## Steps
1. Define days, exact time, and time zone; routines without a time zone drift when you travel.
2. Choose the trigger to text: always, only if changed, or only if urgent.
3. Cap length and format so the routine stays readable on a lock screen.
4. Give an end date or a review date; routines outlive their usefulness silently.

## Guardrail
Recurring instructions keep acting within the scope you set. Review routines weekly.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Watch this for me: you want Doti to do something on a schedule, like a morning briefing. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Wednesday 07 April, before 20:00 or when I say stop. Quiet hours always apply."

**Run.** For you want Doti to do something on a schedule, like a morning briefing, Doti works the skill in order: (1) Define days, exact time, and time zone; routines without a time zone drift when you travel; (2) Choose the trigger to text: always, only if changed, or only if urgent; (3) Cap length and format so the routine stays readable on a lock screen; (4) Give an end date or a review date; routines outlive their usefulness silently. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (you want Doti to do something on a schedule, like a morning briefing), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Recurring instructions keep acting within the scope you set. Review routines weekly — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The threshold is set on the wrong unit or baseline, so real changes never cross it and noise does.** Recovery: Restate threshold with unit, baseline, and one example that should and should not alert; test both.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in routine design (doti), that means 'you want Doti to do something on a schedule, like a morning briefing' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for routine design (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Define days, exact time, and time zone; routines without a time zone drift when you travel.
- [ ] The approval gate held: nothing in routine design (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Doti-specific, applied to routine design (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For routine design (doti) (you want Doti to do something on a schedule, like a morning briefing), this skill rests on documented Doti capability: scheduled routines (for example a 7 AM weekday headline roundup) and persistent memory of preferences, people and projects until deleted or expired (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
