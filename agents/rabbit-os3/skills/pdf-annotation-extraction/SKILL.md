---
name: rabbit-os3-pdf-annotation-extraction
description: "Extract annotations and highlights from PDFs into a cited notes file. Use with rabbit OS3 when this exact situation recurs."
---

# rabbit OS3 — PDF Annotation Extraction

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Extract annotations and highlights from PDFs into a cited notes file.

## Inputs to provide

- PDF folder
- annotation types
- notes format

## Steps

1. Extract highlights with page numbers.
2. Group by document and theme.
3. Flag annotations without context.
4. Save notes beside sources.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Cited notes file. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- The local rabbit agent is high-privilege: terminal, file and app control is powerful and risky, especially in full-access modes.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): moving a project archive between two machines without losing or silently altering anything. The job: Extract annotations and highlights from PDFs into a cited notes file.

- **Input — PDF folder:** ~/Projects/2026-Q1/inbox.
- **Input — Annotation types:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Notes format:** short bullet list, plain language, no jargon, decisions first.

Run: rabbit OS3 works the method in order — extract highlights with page numbers; then group by document and theme; then flag annotations without context. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): cited notes file. In this scenario that arrives as a manifest of files touched, checksums/counts, and anything skipped with its reason, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Extract highlights with page numbers" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of pdf annotation extraction.
- **Failure:** Two files with the same name but different content are treated as duplicates and one is discarded. **Recovery:** compare content (checksum or size plus date), never name alone, before calling anything a duplicate; in pdf annotation extraction specifically, compare the result with the evidence expected (cited notes file) and treat any mismatch as this failure.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; here that means pausing pdf annotation extraction and confirming pdf folder with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: cited notes file.
- [ ] Inputs actually used were the ones named (PDF folder; annotation types; notes format) — nothing extra was pulled in.
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for pdf annotation extraction, against pdf folder).
- [ ] Open a sample of outputs and check content, not just filenames (for pdf annotation extraction, against pdf folder).
- [ ] Boundary held: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.
- [ ] Uncertain, skipped or guessed items in pdf annotation extraction are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed' — in pdf annotation extraction this protects cited notes file.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change.
- Skill-specific boundary for pdf annotation extraction: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.

## Capability grounding and NOT VERIFIED

This skill relies on work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for rabbit OS3
- [rabbit OS3 overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
