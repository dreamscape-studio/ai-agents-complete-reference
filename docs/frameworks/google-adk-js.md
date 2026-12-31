# Google ADK for TypeScript (adk-js) — agent framework reference

Checked 2026-12-25 against the official repository and npm registry.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

Agent Development Kit (ADK) for TypeScript is Google's open-source,
code-first toolkit for building, evaluating and deploying AI agents in
Node.js and the browser. It is a framework you build with, not a hosted
personal agent: you supply the model access, hosting, accounts and safety
policy.

- Repository: https://github.com/google/adk-js (1,595 stars, 330 forks,
  measured 2026-12-31 via GitHub API; licence Apache-2.0 confirmed)
- Licence: Apache-2.0
- Package: `@google/adk` on npm, version 2.7.0 at check time;
  dev tools in `@google/adk-devtools`
- Docs: https://adk.dev/get-started/typescript
- Samples: https://github.com/google/adk-samples
- Requires Node.js 20.19 or newer

## Documented capabilities

- Code-first TypeScript with full type safety; tool parameters validated
  with Zod v3/v4 schemas and compile-time type inference.
- Ships ESM, CommonJS and web bundles for Node.js and browser runtimes.
- Built-in tools for Google Search, Google Maps, Vertex AI Search and URL
  context; MCP server connections; any function wrapped as a tool; code
  execution support.
- Multi-agent orchestration: sequential, parallel, loop and routed
  workflows; delegation to remote agents over the A2A protocol.
- Dev tools: interactive dev UI, CLI scaffolding (`adk create`), local
  testing (`adk run`, `adk web`) and Cloud Run deployment
  (`adk deploy cloud_run`).

## Model access and cost boundary

Running an agent needs model credentials: a Google AI Studio API key, or
Vertex AI with a Google Cloud project and application-default login.
The framework itself is free and Apache-2.0; model usage is billed by the
provider you choose. Nothing runs for free at inference time.

## Staging test (2026-12-25, this reference's own check)

Installed `@google/adk@2.7.0` in an isolated folder with install scripts
disabled, no keys and no accounts: 211 packages, about 135 MB of
node_modules, one deprecation warning (uuid). Constructing an `LlmAgent`
object locally succeeded without credentials; actually running it would
require a Gemini API key or Vertex AI, which was not tested. Treat the
dependency weight as a real cost for small services.

## Fit for a TypeScript relay/connector layer

Useful as an optional agent-runtime adapter behind your own interface,
not as the core of a relay:

- Strengths: typed tools, MCP and A2A support, multi-agent workflows,
  evaluation and dev UI, permissive licence.
- Risks: Google/Gemini gravity in built-in tools and deployment paths;
  heavy dependency tree; fast-moving API (82 releases by check date);
  browser bundles widen the credential-exposure surface if keys reach
  client code; code-execution tools need strict sandboxing.
- Safer shape: keep your own connector contract, add ADK as one
  replaceable adapter, pin versions, run tools server-side with
  least-privilege credentials, and gate any adoption on a measured
  comparison against the existing runtime.

## Attribution

Facts above summarise the official google/adk-js README and npm package
metadata (Apache-2.0, Copyright Google LLC and contributors). This page
is original text under this repository's MIT licence.
