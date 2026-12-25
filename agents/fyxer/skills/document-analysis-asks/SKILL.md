---
name: fyxer-document-analysis-asks
description: Ask Fyxer about attachments at 30 credits each without uploading what should not leave your systems. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Document Analysis Asks



[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Ask Fyxer about attachments at 30 credits each without uploading what should not leave your systems.

## Steps
1. Confirm the document may be processed by a vendor.
2. Ask specific questions, not summarise everything.
3. Verify numbers against the document.
4. Delete or restrict sharing after use where possible.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.

## Worked example

Invented example, using this skill exactly as written — ask Fyxer about attachments at 30 credits each without uploading what should not leave your systems:

- **Input:** the account, seat, or usage page as it stands today, the named owner for this decision, and the current settings or membership list to diff against — concretely, a question from David Chen with a decision due Monday 7 September, four sources already trusted, and one widely repeated claim nobody has checked.
- **Run:** the run follows the steps above, beginning: confirm the document may be processed by a vendor; the step that decides quality here is: verify numbers against the document.
- **Output:** the finished result of document analysis asks for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for David Chen instead of guessed.
- **Human gate:** David Chen approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Plausible claim, invented source.** Symptom: a load-bearing statement carries a citation that does not open, or opens to a page that does not say it. Recovery: open every load-bearing citation yourself; rewrite unsupported claims as opinion or delete them, never leave the citation as decoration.
- **Findings and recommendations blurred.** Symptom: the output mixes what sources say with what the agent thinks you should do, so neither can be challenged cleanly. Recovery: separate evidence from recommendation in distinct sections and label judgement calls as judgement calls.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "verify numbers against the document" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the account, seat, or usage page as it stands today.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.
- [ ] The three claims the decision depends on each open to a dated source that actually supports them.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Material you supplied stays separate from material retrieved from the web, and confidential inputs are never pasted into external tools or shared links.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Training and data use — read carefully"): data is stated never to be sold and third-party providers cannot train on it, but Fyxer's own model training is opt-out and its help centre describes keeping copies of emails for 12 months — exact retention for recordings, transcripts, chat, and Spaces is NOT VERIFIED here.
- Least access for this job: the following are in scope — the account, seat, or usage page as it stands today, the named owner for this decision, and the current settings or membership list to diff against — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Chat, briefings, and profiles") documents asking Fyxer in its hub, Slack, Teams, or by email, backed by a personal profile built from your mail and writing. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Training and data use — read carefully"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.
