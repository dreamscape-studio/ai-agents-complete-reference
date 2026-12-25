---
name: receipt-and-confirmation-filing
description: "Receipt And Confirmation Filing skill."
---

# Poke — Receipt and Confirmation Filing

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Have confirmations and receipts spotted in mail and summarised into one running list you keep outside Poke.

## When to use it

Use this skill when: have confirmations and receipts spotted in mail and summarised into one running list you keep outside Poke.

## Inputs to give Poke

What counts as a confirmation, where you file it

## Method

1. Define confirmation types: booking, payment, delivery.
2. Ask for amount, date, reference in one line each.
3. Copy the list to your own notes weekly.
4. Flag confirmations with no matching task.

## Guardrail

Poke's summary is not your archive; keep your own copies.

## Done when

A portable record that survives leaving Poke.

## Copy-ready starter

```text
Help me with: receipt and confirmation filing. Inputs: What counts as a confirmation, where you file it. Ask me before spending, sending, or booking anything. Report back with: a portable record that survives leaving Poke.
```

## Worked example

Illustrative scenario (invented details): a downloads folder with 300 files, three versions of the same report and no naming discipline. The job: Have confirmations and receipts spotted in mail and summarised into one running list you keep outside Poke.

- **Input — What counts as a confirmation:** confirmation number plus a screenshot/link that can be checked in under a minute.
- **Input — Where you file it:** the 12 files added since Monday, named in the brief.

Run: Poke works the method in order — define confirmation types: booking, payment, delivery; then ask for amount, date, reference in one line each; then copy the list to your own notes weekly. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a portable record that survives leaving Poke. In this scenario that arrives as a mapping table (old to new, source to destination) with counts reconciled, dated and checkable against the source in under a minute.

Boundary in play: poke's summary is not your archive; keep your own copies. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Define confirmation types: booking, payment, delivery" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of receipt and confirmation filing.
- **Failure:** A batch operation renames, moves or overwrites the wrong set because the pattern matched more than intended. **Recovery:** require a preview mapping every affected item before anything changes, and approve the mapping, not the intention; here that means pausing receipt and confirmation filing and confirming what counts as a confirmation with the owner before continuing.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; in receipt and confirmation filing specifically, compare the result with the evidence expected (a portable record that survives leaving Poke) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: a portable record that survives leaving Poke.
- [ ] Inputs actually used were the ones named (What counts as a confirmation; where you file it) — nothing extra was pulled in.
- [ ] Open a sample of outputs and check content, not just filenames (for receipt and confirmation filing, against what counts as a confirmation).
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for receipt and confirmation filing, against what counts as a confirmation).
- [ ] Boundary held: poke's summary is not your archive; keep your own copies.
- [ ] Uncertain, skipped or guessed items in receipt and confirmation filing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation — in receipt and confirmation filing this protects a portable record that survives leaving Poke.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change.
- Skill-specific boundary for receipt and confirmation filing: poke's summary is not your archive; keep your own copies.

## Capability grounding and NOT VERIFIED

This skill relies on messaging-native delegation with inbox/calendar watching and proactive messages, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
