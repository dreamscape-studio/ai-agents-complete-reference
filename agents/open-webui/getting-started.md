# Open WebUI — getting started

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Open WebUI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## A safe first week

1. Day 1: set up from the official link in [sources.md](sources.md); keep the install local or self-hosted, bind any API to localhost or your own authenticated proxy, and harden any optional cloud account (strong password, two-factor where offered).
2. Day 2: one low-stakes real task from the [skills](skills/README.md) index; check the output against your records.
3. Day 3: test context and correction within a session: give it a fact, then correct it and confirm the correction is used; note what does not persist between sessions.
4. Day 4: test export and deletion paths before you depend on them.
5. Day 5: run the [benchmarks](benchmarks/README.md) scorecard on your first tasks.
6. Day 6: set approval rules in writing: spending, sending, deleting always wait for your yes.
7. Day 7: decide keep, adjust or leave from evidence, not enthusiasm.

## Honest limits to plan around

- Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT
- Enterprise pricing is not published (custom quote) — NOT VERIFIED; budget holders must contact the vendor
- It is a large web application you must patch, back up and secure yourself; frequent releases and security advisories mean upgrade discipline is required
- Quality depends entirely on connected models and providers; cloud API keys mean prompts leave your server and per-token bills apply
- Advanced features (web search, voice, image/video, terminals) need extra providers, containers or configuration and may not work in a minimal install
