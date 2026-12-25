# Self-Host Plan Prompt

[Comma overview](../README.md) | [Prompts index](README.md) | [Sources](../sources.md)

## Use this when
Planning a self-host before installing. This prompt is written for Comma's Docker Compose self-host; it assumes the result lands as a persistent task you can review on another device, not as a disposable chat answer.

## Copy-ready prompt
```text
Handle this as a Comma task using Docker Compose self-host: planning a self-host before installing.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone].
Ceiling: [money / credits / own-key spend]. Approval gate: pause at needs-review before paying, sending, booking, cancelling or widening access.
Deliver host, database, backup and update plan. Show totals, recipient and terms at the gate, and finish with evidence I can verify outside Comma.
If you cannot complete it, stop and report what you tried, what it cost, and the safest next option. Do not guess missing facts; mark them unknown.
```

## Fill in well
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: compose file treated as operations.
- Name the review surface if you will approve from Signal, Telegram or iMessage, and require totals to be echoed there.
- State a stop condition for anything recurring, so a Loop or routine cannot run forever by default.

## Weaker version to avoid
"Just handle planning a self-host before installing for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
