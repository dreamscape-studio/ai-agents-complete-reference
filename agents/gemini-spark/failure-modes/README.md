# Gemini Spark failure modes index

[Gemini Spark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

Unofficial, original, MIT-licensed failure modes library for Gemini Spark, checked 2026-12-25. 10 items.

- [Schedule blocked by task cap](schedule-blocked-by-task-cap.md) — A time-critical schedule does not run because fifteen tasks are already running; free capacity and re-plan.
- [Wrong calendar event changed](wrong-calendar-event-changed.md) — Task reschedules the wrong event with a similar name; restore it and tighten naming rules.
- [Bulk task deletion surprise](bulk-task-deletion-surprise.md) — A bulk Google Tasks action deletes more than intended; restore from your list export and narrow future requests.
- [Prompt injection in a document](prompt-injection-in-a-document.md) — Hidden instructions in a document try to redirect a task; stop it, quarantine the source, and report.
- [Browser sign-in pause loop](browser-sign-in-pause-loop.md) — A web errand pauses repeatedly for sign-in takeover; decide local versus remote browser and credential handling.
- [Unsourced research output](unsourced-research-output.md) — A briefing arrives without usable citations; re-ask with source requirements or discard it.
- [Connected app silently unused](connected-app-silently-unused.md) — Task ignores a connected app and answers from general knowledge; check connection, scope, and phrasing.
- [Payment cap blocks checkout](payment-cap-blocks-checkout.md) — A legitimate checkout hits the spending cap; verify the basket, then raise the cap deliberately or pay manually.
- [Shared doc edit surprise](shared-doc-edit-surprise.md) — Task edits a shared document beyond the confirmed plan; revert, notify editors, and tighten confirmation.
- [Region feature disappearance](region-feature-disappearance.md) — A feature vanishes after travel or account region change; verify availability and rebuild the routine without it.
