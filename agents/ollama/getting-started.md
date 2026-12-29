# Ollama — getting started

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Ollama or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## A safe first week

1. Day 1: set up from the official link in [sources.md](sources.md); keep the install local or self-hosted, bind any API to localhost or your own authenticated proxy, and harden any optional cloud account (strong password, two-factor where offered).
2. Day 2: one low-stakes real task from the [skills](skills/README.md) index; check the output against your records.
3. Day 3: test context and correction within a session: give it a fact, then correct it and confirm the correction is used; note what does not persist between sessions.
4. Day 4: test export and deletion paths before you depend on them.
5. Day 5: run the [benchmarks](benchmarks/README.md) scorecard on your first tasks.
6. Day 6: set approval rules in writing: spending, sending, deleting always wait for your yes.
7. Day 7: decide keep, adjust or leave from evidence, not enthusiasm.

## Honest limits to plan around

- Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- Model licences vary by model and are separate from Ollama's MIT licence; check each model's terms before commercial use
- Cloud use sends prompts to Ollama's servers, needs an account/API key, and is billed per token beyond included credits; unused included credits do not roll over (official pricing FAQ, checked 2026-12-29)
- Compatibility is a subset: official docs note some Anthropic/OpenAI features (for example hosted web search and some tool controls) are not fully supported, and cloud structured outputs are unsupported
