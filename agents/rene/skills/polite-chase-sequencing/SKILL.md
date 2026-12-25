---
name: polite-chase-sequencing
description: "Polite Chase Sequencing skill."
---

# Polite Chase Sequencing

[Rene overview](../../README.md) | [Skills](../README.md)

Sequence at most two polite chases with increasing specificity and a hard stop, each draft shown before sending.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Sequence at most two polite chases with increasing specificity and a hard stop, each draft shown before sending. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Follow-Up:** who owes what, when it was promised, tone and stop rule.

## Workflow

1. State the outstanding item in one sentence
2. Draft the chase with a specific, easy next step
3. Set the stop rule: reply, refusal, or second chase
4. Hold every draft for approval before sending

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Chasing on a schedule after the other side has already replied in another thread.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The draft, its send window, and the stop rule in writing. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Polite Chase Sequencing: Sequence at most two polite chases with increasing specificity and a hard stop, each draft shown before sending. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Sequence at most two polite chases with increasing specificity and a hard stop, each draft shown before sending.

- **Input — Who owes what:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — When it was promised:** the current, dated version from Alder & Co., not last month's copy.
- **Input — Tone and stop rule:** short bullet list, plain language, no jargon, decisions first.

Run: Rene works the method in order — state the outstanding item in one sentence; then draft the chase with a specific, easy next step; then set the stop rule: reply, refusal, or second chase. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): the draft, its send window, and the stop rule in writing. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft the chase with a specific, easy next step" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of polite chase sequencing.
- **Failure:** Chasing on a schedule after the other side has already replied in another thread. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for polite chase sequencing, against who owes what.
- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; in polite chase sequencing specifically, compare the result with the evidence expected (the draft, its send window, and the stop rule in writing) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the draft, its send window, and the stop rule in writing.
- [ ] Inputs actually used were the ones named (who owes what; when it was promised; tone and stop rule) — nothing extra was pulled in.
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for polite chase sequencing, against who owes what).
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for polite chase sequencing, against who owes what).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in polite chase sequencing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there — in polite chase sequencing this protects the draft, its send window, and the stop rule in writing.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Skill-specific boundary for polite chase sequencing: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents drafting messages and next steps for review before sensitive actions; [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
