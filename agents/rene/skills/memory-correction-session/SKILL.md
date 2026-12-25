---
name: memory-correction-session
description: "Memory Correction Session skill."
---

# Memory Correction Session

[Rene overview](../../README.md) | [Skills](../README.md)

Audit what Rene remembers about preferences, people, and routines, correct errors in one pass, and confirm deletions explicitly.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Audit what Rene remembers about preferences, people, and routines, correct errors in one pass, and confirm deletions explicitly. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Memory:** facts to check, preferences that may be stale, deletions to confirm.

## Workflow

1. Ask Rene to list what it remembers, grouped by type
2. Correct errors in one pass, not one message at a time
3. Confirm each deletion explicitly
4. Re-run the list to verify the corrections stuck

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Assuming a correction in chat permanently changed stored memory without a repeat-back.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A corrected list with deletions confirmed in the thread. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Memory Correction Session: Audit what Rene remembers about preferences, people, and routines, correct errors in one pass, and confirm deletions explicitly. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): correcting a wrong 'fact' the agent has been confidently reusing for weeks. The job: Audit what Rene remembers about preferences, people, and routines, correct errors in one pass, and confirm deletions explicitly.

- **Input — Facts to check:** the current, dated version from Fernwood Clinic, not last month's copy.
- **Input — Preferences that may be stale:** the current, dated version from Alder & Co., not last month's copy.
- **Input — Deletions to confirm:** as written in the brief, with anything missing flagged rather than assumed.

Run: Rene works the method in order — ask Rene to list what it remembers, grouped by type; then correct errors in one pass, not one message at a time; then confirm each deletion explicitly. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a corrected list with deletions confirmed in the thread. In this scenario that arrives as an export file plus a list of topics deliberately excluded from memory, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Correct errors in one pass, not one message at a time" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of memory correction session.
- **Failure:** Assuming a correction in chat permanently changed stored memory without a repeat-back. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for memory correction session, against facts to check.
- **Failure:** A wrong or outdated preference is stored and then applied everywhere, compounding the error. **Recovery:** correct at the source, ask what else was derived from it, and re-check the next few outputs; here that means pausing memory correction session and confirming facts to check with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a corrected list with deletions confirmed in the thread.
- [ ] Inputs actually used were the ones named (facts to check; preferences that may be stale; deletions to confirm) — nothing extra was pulled in.
- [ ] Confirm an export exists, is recent, and opens correctly (for memory correction session, against facts to check).
- [ ] Ask the agent to state what it believes about the topic and compare it with reality (for memory correction session, against facts to check).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in memory correction session are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Decide in advance which topics are never stored — health, money, family, credentials — and enforce the exclusion list — in memory correction session this protects a corrected list with deletions confirmed in the thread.
- Corrections replace, not accumulate: an old wrong fact left beside the new one will resurface.
- Notes about other people stay minimal and factual; they are your working memory, not a dossier to share.
- Skill-specific boundary for memory correction session: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents memory of useful context and proactive surfacing of changes; [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
