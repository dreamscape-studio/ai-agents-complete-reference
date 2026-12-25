# Memory contradictions — Hark Pro prompt

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when asking Hark to surface contradictions in what it remembers. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for asking Hark to surface contradictions in what it remembers in one sentence, with deadline and timezone
- Source records or links Hark Pro should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the contradiction list with corrections will be filed outside Hark Pro

## Copy-ready prompt

```text
Help me with asking Hark to surface contradictions in what it remembers. Work from the inputs I provide and flag gaps instead of guessing. Stay within [ceiling] and finish by [deadline with timezone]. Stop and ask me before deleting memory without reviewing it. When done, give me the contradiction list with corrections with the source evidence I can check in under a minute. If nothing fits, report the closest options instead of proceeding.
```

## Steps

1. Replace every bracketed field for asking Hark to surface contradictions in what it remembers; delete options that do not apply rather than leaving ambiguity.
2. Confirm the ceiling, dates with timezone, and stop point match your standing rules before sending.
3. Send the prompt unchanged in structure, keeping its approval gate even for familiar task types.
4. Check the reply's evidence against the source, especially totals, dates and names.
5. File the contradiction list with corrections and note any wording change that made the result better, for reuse.

## Approval gate

Stop and get an explicit yes before deleting memory without reviewing it. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the contradiction list with corrections exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is deleting memory without reviewing it; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Hark Pro prompts](README.md)
- [Hark Pro overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
