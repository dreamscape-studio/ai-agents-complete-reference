---
name: doti-app-versus-text-choice
description: "App Versus Text Choice with Doti, the texting AI assistant. Use when: You have an iPhone and wonder whether to install the optional app."
---

# App Versus Text Choice (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You have an iPhone and wonder whether to install the optional app.

## Steps
1. Texting needs no download; the app adds voice messages, quoted replies, reactions, history search, and push controls.
2. App requires an existing account and iOS 18 or later; it is free to download.
3. Try texting first during the trial; add the app if history search or voice matters.
4. Check notification settings so app and Messages do not double-alert you.

## Guardrail
The app is a window, not the service. Account and billing live with the service, not the download.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: you have an iPhone and wonder whether to install the optional app. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by the evening before 10 September."

**Run.** For you have an iPhone and wonder whether to install the optional app, Doti works the skill in order: (1) Texting needs no download; the app adds voice messages, quoted replies, reactions, history search, and push controls; (2) App requires an existing account and iOS 18 or later; it is free to download; (3) Try texting first during the trial; add the app if history search or voice matters; (4) Check notification settings so app and Messages do not double-alert you. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (you have an iPhone and wonder whether to install the optional app), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **The app is a window, not the service. Account and billing live with the service, not the download — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A draft answers an older message in the thread, not the latest one.** Recovery: Quote the exact message being answered in the decision list and re-check thread state before sending.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in app versus text choice (doti), that means 'you have an iPhone and wonder whether to install the optional app' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Evidence for app versus text choice (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Texting needs no download; the app adds voice messages, quoted replies, reactions, history search, and push controls.
- [ ] The approval gate held: nothing in app versus text choice (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Group threads are treated as public to the group; nothing private is drafted into them.
- Doti-specific, applied to app versus text choice (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For app versus text choice (doti) (you have an iPhone and wonder whether to install the optional app), this skill rests on documented Doti capability: texting a request the way you would text a person; Doti keeps working in the background after you put your phone down and texts back a report of what it found and did (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
