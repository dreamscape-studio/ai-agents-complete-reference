# Ollama — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Ollama or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Local model runtime and chat on macOS, Windows and Linux, plus a Docker image, for open-weight models pulled from the Ollama library | Verify with one low-stakes real task and compare against your own records |
| Command-line workflow to pull, run, list, show, copy, create and remove models, including customised models built from a Modelfile | Check the approval gate before anything sends, spends or deletes |
| Local REST API on localhost port 11434 for chat, generation, embeddings and model management | Test export and deletion before depending on this |
| OpenAI-compatible API subset and Anthropic Messages API subset so existing clients and coding agents can point at local or cloud models | Confirm current limits on the official page; pricing and caps change quietly |
| Tool calling (function calling), including parallel and multi-turn agent loops, with compatible models | Keep secrets and other people's private data out of the first test |
| Structured outputs enforcing a JSON schema on local model responses (cloud models currently do not support structured outputs, per official docs) | Measure time and corrections, not just whether it answered |
| Vision input with compatible multimodal models, accepting images alongside text in CLI, API and SDKs | Re-check after updates; documented behaviour can drift |
| Text embeddings via the embed API for semantic search, retrieval and RAG pipelines built by the user | Name the evidence that proves it worked before you start |
| Thinking controls with compatible reasoning models, and streaming responses in CLI, API and SDKs | Try the failure case once: missing input, wrong name, tight deadline |
| Official Python and JavaScript libraries for building personal assistants and automations on local or cloud models | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- Model licences vary by model and are separate from Ollama's MIT licence; check each model's terms before commercial use
- Cloud use sends prompts to Ollama's servers, needs an account/API key, and is billed per token beyond included credits; unused included credits do not roll over (official pricing FAQ, checked 2026-12-29)
- Compatibility is a subset: official docs note some Anthropic/OpenAI features (for example hosted web search and some tool controls) are not fully supported, and cloud structured outputs are unsupported
