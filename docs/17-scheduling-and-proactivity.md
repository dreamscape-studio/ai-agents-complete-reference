# 17 — Scheduling, watching, and proactivity

**What it is:** Background work: one-time or recurring tasks, watching sources, and proactive alerts when something is new.
**How it works:** Periodic checking (polling), not live watching: each run looks, compares against the previous state, and reports only on an actual change if that is what you asked. Timing is approximate within minutes. Watching informs you after an event and cannot prevent it; prevention belongs to the service's own tools.
**When it helps:** A reminder before a deadline, an hourly platform check, a morning report, following a price or availability.
**Limits:** A change that happens and reverts between two checks may be missed; there are no built-in quiet hours — put your rule in the task instructions; a background task cannot ask you questions mid-run, it reports the result.
**General activation status:** Built in; create tasks in natural language and edit or stop them whenever you like.

Guide checked 2026-12-29. Unofficial community reference: features, limits and availability vary by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page. This repository also covers 49 personal agents besides Muse — see [agents/](../agents/README.md) and the [choose-agent guides](../guides/choose-agent/README.md).
