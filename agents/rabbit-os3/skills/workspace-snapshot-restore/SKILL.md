---
name: rabbit-os3-workspace-snapshot-restore
description: "Snapshot a workspace before risky work and restore it cleanly if needed. Use with rabbit OS3 when this exact situation recurs."
---

# rabbit OS3 — Workspace Snapshot Restore

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Snapshot a workspace before risky work and restore it cleanly if needed.

## Inputs to provide

- workspace folder
- snapshot location
- restore criteria

## Steps

1. Copy or archive the workspace with date.
2. Verify snapshot opens.
3. Define restore triggers in advance.
4. Test restore to a scratch folder.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Verified snapshot and restore test. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Hybrid cloud design: chats, memory and task content pass through rabbit and the model provider even when execution is local.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): moving a project archive between two machines without losing or silently altering anything. The job: Snapshot a workspace before risky work and restore it cleanly if needed.

- **Input — Workspace folder:** ~/Projects/2026-Q1/inbox.
- **Input — Snapshot location:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Restore criteria:** the written rules in the brief; anything ambiguous is queued, not guessed.

Run: rabbit OS3 works the method in order — copy or archive the workspace with date; then verify snapshot opens; then define restore triggers in advance. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): verified snapshot and restore test. In this scenario that arrives as a manifest of files touched, checksums/counts, and anything skipped with its reason, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Copy or archive the workspace with date" goes wrong in that the destructive step catches items outside the intended set because the selection rule matched more than expected. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of workspace snapshot restore.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; here that means pausing workspace snapshot restore and confirming workspace folder with the owner before continuing.
- **Failure:** Two files with the same name but different content are treated as duplicates and one is discarded. **Recovery:** compare content (checksum or size plus date), never name alone, before calling anything a duplicate; here that means pausing workspace snapshot restore and confirming workspace folder with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: verified snapshot and restore test.
- [ ] Inputs actually used were the ones named (workspace folder; snapshot location; restore criteria) — nothing extra was pulled in.
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for workspace snapshot restore, against workspace folder).
- [ ] Confirm the backup/snapshot exists and can be opened before deleting or overwriting anything (for workspace snapshot restore, against workspace folder).
- [ ] Boundary held: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.
- [ ] Uncertain, skipped or guessed items in workspace snapshot restore are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change — in workspace snapshot restore this protects verified snapshot and restore test.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Skill-specific boundary for workspace snapshot restore: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.

## Capability grounding and NOT VERIFIED

Documented basis: work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for rabbit OS3
- [rabbit OS3 overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
