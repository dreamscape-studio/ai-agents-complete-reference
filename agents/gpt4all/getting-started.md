# GPT4All — getting started

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with GPT4All or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## A safe first week

1. Day 1: set up from the official link in [sources.md](sources.md); keep the install local or self-hosted, bind any API to localhost or your own authenticated proxy, and harden any optional cloud account (strong password, two-factor where offered).
2. Day 2: one low-stakes real task from the [skills](skills/README.md) index; check the output against your records.
3. Day 3: test context and correction within a session: give it a fact, then correct it and confirm the correction is used; note what does not persist between sessions.
4. Day 4: test export and deletion paths before you depend on them.
5. Day 5: run the [benchmarks](benchmarks/README.md) scorecard on your first tasks.
6. Day 6: set approval rules in writing: spending, sending, deleting always wait for your yes.
7. Day 7: decide keep, adjust or leave from evidence, not enthusiasm.

## Honest limits to plan around

- Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page
- Newer GGUF architectures released after its bundled backend may fail to load, and the curated model catalog can lag current releases
- Quality and speed are bounded by local hardware; larger models need substantial RAM or VRAM and CPU-only generation can be slow
- LocalDocs is snippet retrieval, not whole-document understanding: defaults retrieve few short excerpts and answers can still hallucinate
- Linux build is x86-64 only with no ARM build, macOS requires Monterey 12.6 or newer, and individual model licences vary despite the app being MIT
