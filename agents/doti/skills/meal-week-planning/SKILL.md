---
name: doti-meal-week-planning
description: "Meal Week Planning with Doti, the texting AI assistant. Use when: Dinners need a plan that respects budget and preferences."
---

# Meal Week Planning (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Dinners need a plan that respects budget and preferences.

## Steps
1. Give household size, dietary rules, budget, and cooking time per night.
2. Ask for a five-night plan plus a consolidated shopping list.
3. Use memory: teach dislikes once, correct violations immediately.
4. Approve any grocery order step separately; planning is not purchasing.

## Guardrail
Nutrition claims from the web vary. Treat plans as convenience, not medical advice.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Support this routine: dinners need a plan that respects budget and preferences. Check in at Monday 19 July, before 18:00, keep it to one short message, and never present tracking as medical advice. If I report symptoms, tell me to contact a professional instead of interpreting them."

**Run.** For dinners need a plan that respects budget and preferences, Doti works the skill in order: (1) Give household size, dietary rules, budget, and cooking time per night; (2) Ask for a five-night plan plus a consolidated shopping list; (3) Use memory: teach dislikes once, correct violations immediately; (4) Approve any grocery order step separately; planning is not purchasing. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a dated log entry you can show a clinician: what was taken/done, when, and any note you added, tied to this job (dinners need a plan that respects budget and preferences), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Nutrition claims from the web vary. Treat plans as convenience, not medical advice — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Tracking data is treated as a diagnosis, and reassurance replaces professional care.** Recovery: Keep the agent to organising notes and reminders; symptoms, dosage changes, and crisis go to qualified humans.
- **An errand batch assumes a shop, service, or person is available and the whole batch collapses on the day.** Recovery: Confirm opening hours/availability from the source before the run, and name a fallback for the critical item.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in meal week planning (doti), that means 'dinners need a plan that respects budget and preferences' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm reminder times in your current timezone after any travel or clock change.
- [ ] Confirm what health entries exist in memory and erase anything the routine no longer needs.
- [ ] Evidence for meal week planning (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give household size, dietary rules, budget, and cooking time per night.
- [ ] The approval gate held: nothing in meal week planning (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Health data is minimum-necessary: share only what the routine needs, prefer read-only, and review what is remembered monthly.
- Wearable/device data shared for a routine is reviewed for what else it reveals (location, sleep, cycle) before connecting.
- The agent is not a therapist, doctor, or substitute for professional advice; crisis or medical decisions go to qualified humans.
- Doti-specific, applied to meal week planning (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Location and routine patterns (when the home is empty) are sensitive; share them only with named people who need them.

## Capability grounding

For meal week planning (doti) (dinners need a plan that respects budget and preferences), this skill rests on documented Doti capability: trip and weekend planning with venue and lodging suggestions (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
