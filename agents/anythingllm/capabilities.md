# AnythingLLM — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with AnythingLLM or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Workspace-scoped document chat with retrieved context and source citations | Verify with one low-stakes real task and compare against your own records |
| Ingestion of PDFs, text, office documents, web content, and other supported document types | Check the approval gate before anything sends, spends or deletes |
| Built-in local LLM engine for compatible GGUF models on CPU or supported GPUs | Test export and deletion before depending on this |
| Connections to numerous local and cloud LLM providers, including Ollama, LM Studio, OpenAI, and Anthropic | Confirm current limits on the official page; pricing and caps change quietly |
| Configurable embedding models and vector databases, with LanceDB available by default | Keep secrets and other people's private data out of the first test |
| Workspace agents for tasks such as web browsing, document work, and tool use | Measure time and corrections, not just whether it answered |
| No-code agent flows, custom agent skills, and Model Context Protocol server support in supported deployments | Re-check after updates; documented behaviour can drift |
| Dynamic model routing, user or workspace memories, and cron-scheduled agent tasks | Name the evidence that proves it worked before you start |
| Multi-user Docker deployment with permissions, custom roles, theming, and white-labeling | Try the failure case once: missing input, wrong name, tight deadline |
| Developer API and an embeddable website chat widget in the Docker deployment | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- Multi-user permissioning, custom roles, white-labeling, and the embeddable widget are Docker-version features rather than desktop features
- Local-model quality and speed depend heavily on available RAM, CPU, GPU, and model size; the default LanceDB path also has an AVX2 requirement on x86 systems
- Anonymous telemetry is present unless disabled, and prompts or documents sent to a selected cloud provider leave the local machine; the current Desktop Pro subscription price was NOT VERIFIED from an official pricing page
