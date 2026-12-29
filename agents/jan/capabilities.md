# Jan — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Jan or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Download and run local LLMs such as Llama, Gemma, Qwen and GPT-oss from Hugging Face | Verify with one low-stakes real task and compare against your own records |
| Browse the Hub with hardware-fit indicators before downloading a model | Check the approval gate before anything sends, spends or deletes |
| Mix local models with cloud providers including OpenAI, Anthropic, Google, Mistral, Groq and MiniMax | Test export and deletion before depending on this |
| Connect custom OpenAI- or Anthropic-compatible endpoints | Confirm current limits on the official page; pricing and caps change quietly |
| Create custom Assistants for specialised tasks | Keep secrets and other people's private data out of the first test |
| Organise work with Projects and run autonomous Agents | Measure time and corrections, not just whether it answered |
| Extend through Model Context Protocol (MCP) servers | Re-check after updates; documented behaviour can drift |
| Built-in web search and fetch tools, or another search provider through MCP | Name the evidence that proves it worked before you start |
| Serve models through a local OpenAI-compatible API at localhost:1337 | Try the failure case once: missing input, wrong name, tight deadline |
| Jan's own small models, including Jan-Code-4B for local coding and Jan-v2-VL for vision/agentic tasks, subject to hardware | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- Principally single-user desktop; no official mobile or multi-user team edition verified
- 0.x versioning: settings, CLI surface and integrations may change between releases
- Small local models can produce confident errors; source checking still required for professional, medical, legal or financial work
