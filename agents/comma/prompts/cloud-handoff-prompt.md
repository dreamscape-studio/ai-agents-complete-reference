# Cloud Handoff Prompt

[Comma overview](../README.md) | [Prompts index](README.md) | [Sources](../sources.md)

## Use this when
Handing work over before closing your mac. This prompt is written for Comma's cloud computer; it assumes the result lands as a persistent task you can review on another device, not as a disposable chat answer.

## Copy-ready prompt
```text
Handle this as a Comma task using cloud computer: handing work over before closing your Mac.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone].
Ceiling: [money / credits / own-key spend]. Approval gate: pause at needs-review before paying, sending, booking, cancelling or widening access.
Deliver state, files and next step recorded for the cloud workspace. Show totals, recipient and terms at the gate, and finish with evidence I can verify outside Comma.
If you cannot complete it, stop and report what you tried, what it cost, and the safest next option. Do not guess missing facts; mark them unknown.
```

## Fill in well
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: missing local-only files.
- Name the review surface if you will approve from Signal, Telegram or iMessage, and require totals to be echoed there.
- State a stop condition for anything recurring, so a Loop or routine cannot run forever by default.

## Weaker version to avoid
"Just handle handing work over before closing your Mac for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
