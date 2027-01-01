# PrivateGPT — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with PrivateGPT or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Claude-style messages API with streaming, async operation and token counting | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| File and artifact ingestion, including PDF and document parsing for retrieval | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Retrieval with citations and agentic RAG over your private documents | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Built-in tools mirroring the Claude API: web search, web fetch and code execution | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Custom tools and MCP connectors, including remote MCP servers | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Structured access to databases and CSV/tabular data, including text-to-SQL style querying | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Embeddings and orchestration against your own OpenAI-compatible inference server | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Skills support (basic, per the project's own compatibility table) | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Token-based API authentication for the local deployment | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Built-in workbench UI at /ui for testing ingestion, retrieval, tools and requests | State the goal, the deadline, the approval limit, and what evidence proves it is done |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- It runs no models itself: you must provision, size and maintain an inference server plus an embedding model, and answer quality is capped by the local models you can afford to run
- No OAuth or organisation management in the open layer (per the project's compatibility table); multi-user governance means building it yourself or buying Zylon
- Web search/fetch and code-execution tools can break the privacy boundary if enabled carelessly; each tool needs an explicit data-flow decision
- Enterprise features (RBAC, LDAP/AD, audit logs, air-gapped operation, support) belong to the commercial Zylon platform; open-core limits must be checked before committing
