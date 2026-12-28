# AnythingLLM — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with AnythingLLM or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Workspace-scoped document chat with retrieved context and source citations | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Ingestion of PDFs, text, office documents, web content, and other supported document types | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Built-in local LLM engine for compatible GGUF models on CPU or supported GPUs | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Connections to numerous local and cloud LLM providers, including Ollama, LM Studio, OpenAI, and Anthropic | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Configurable embedding models and vector databases, with LanceDB available by default | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Workspace agents for tasks such as web browsing, document work, and tool use | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| No-code agent flows, custom agent skills, and Model Context Protocol server support in supported deployments | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Dynamic model routing, user or workspace memories, and cron-scheduled agent tasks | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Multi-user Docker deployment with permissions, custom roles, theming, and white-labeling | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Developer API and an embeddable website chat widget in the Docker deployment | State the goal, the deadline, the approval limit, and what evidence proves it is done |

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
