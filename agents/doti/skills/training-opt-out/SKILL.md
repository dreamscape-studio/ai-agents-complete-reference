---
name: doti-training-opt-out
description: "Training Opt-Out with Doti, the texting AI assistant. Use when: You do not want eligible interactions used to improve Wordbricks models."
---

# Training Opt-Out (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You do not want eligible interactions used to improve Wordbricks models.

## Steps
1. Opt out early, in-product where available or by contacting the company.
2. Note the date and any confirmation you receive.
3. Remember exclusions already documented: Google data, Vault credentials/cards, messaging consent.
4. Re-check after major policy updates; terms and privacy pages carry update dates.

## Guardrail
Opt-out covers general model training, not operation, security, or abuse prevention processing.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Audit this with me: you do not want eligible interactions used to improve Wordbricks models. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by the evening before 06 July. Change nothing until I say so."

**Run.** For you do not want eligible interactions used to improve Wordbricks models, Doti works the skill in order: (1) Opt out early, in-product where available or by contacting the company; (2) Note the date and any confirmation you receive; (3) Remember exclusions already documented: Google data, Vault credentials/cards, messaging consent; (4) Re-check after major policy updates; terms and privacy pages carry update dates. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (you do not want eligible interactions used to improve Wordbricks models), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Opt-out covers general model training, not operation, security, or abuse prevention processing — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A connected account is the wrong one (personal vs work/family) and data lands in the wrong place.** Recovery: Name the exact account in the brief and verify the connected identity on the provider page before first use.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in training opt-out (doti), that means 'you do not want eligible interactions used to improve Wordbricks models' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Evidence for training opt-out (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Opt out early, in-product where available or by contacting the company.
- [ ] The approval gate held: nothing in training opt-out (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Doti-specific, applied to training opt-out (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For training opt-out (doti) (you do not want eligible interactions used to improve Wordbricks models), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
