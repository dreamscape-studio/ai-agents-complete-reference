# Open Interpreter — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Open Interpreter or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Open Interpreter began in 2023 as a local natural-language code-execution agent; the current official terminal product is a Rust agent designed for low-cost and open-weight models such as Kimi, Qwen and DeepSeek. It reads and edits project files, runs commands inside an OS-level sandbox, supports many hosted and local providers, and reuses portable configuration such as AGENTS.md, skills and MCP servers. A related desktop app extends the approach to files, browsers and Office documents. The original Python implementation continues separately as a community fork; do not confuse the two.

| Field | Detail |
|---|---|
| Official name | Open Interpreter |
| Maker | Open Interpreter project, created by Killian Lucas |
| Type | Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app |
| GitHub repository | Official repository openinterpreter/openinterpreter: 69,166 stars, 5,960 forks, measured 2026-12-31 via GitHub |
| Checked | 2026-12-27 |

## Documented capabilities at a glance

- Reads project files, edits code, reviews changes and runs terminal commands from natural language
- Native OS-level sandboxing on macOS, Linux and Windows
- Sandbox mode separated from approval policy: read-only, workspace-write and full-access profiles
- Filesystem and network gating with explicit approval before escalating beyond the workspace
- Switch providers and models from the terminal UI with /model
- Built-in providers (OpenAI, Amazon Bedrock, Ollama, LM Studio) plus a catalog including Anthropic, OpenRouter, DeepSeek, Kimi, Qwen and Groq
- Custom OpenAI-compatible, Responses-compatible and Anthropic Messages-compatible providers
- Model-specific harnesses switchable with /harness, including Claude Code, Kimi CLI, Qwen Code and SWE-agent shapes
- Reuses AGENTS.md, shared .agents/skills, skills, MCP servers and hooks
- Session resume/fork, non-interactive exec, ACP editor integration and a built-in QA skill for testing interfaces

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Model choice and cost control: harnesses tuned for low-cost/open-weight models reduce single-vendor dependence
- Local and bring-your-own-key options keep requests off Open Interpreter servers, per the official FAQ
- Portability through AGENTS.md, .agents/skills, MCP and ACP standards
- Sandbox-first execution with explicit permission profiles and approval prompts

## Honest limits

- Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- Quality depends heavily on the chosen model and harness; low-cost models are less reliable on ambiguous long-horizon work
- Product-line confusion: Rust terminal agent, desktop app, legacy Python project and dormant 01 device work are distinct
- Former hosted-model service routed requests through Open Interpreter servers with logs kept up to 30 days (official privacy policy, past tense, updated 2026-12-29); desktop control availability NOT VERIFIED

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-27 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Open Interpreter
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Open Interpreter-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

| Category | Items |
|---|---:|
| [skills](skills/README.md) | 80 |
| [prompts](prompts/README.md) | 60 |
| [templates](templates/README.md) | 60 |
| [examples](examples/README.md) | 26 |
| [checklists](checklists/README.md) | 26 |
| [glossaries](glossaries/README.md) | 8 |
| [decision-trees](decision-trees/README.md) | 8 |
| [rubrics](rubrics/README.md) | 8 |
| [playbooks](playbooks/README.md) | 18 |
| [case-studies](case-studies/README.md) | 6 |
| [comparisons](comparisons/README.md) | 6 |
| [troubleshooting](troubleshooting/README.md) | 18 |
| [message-packs](message-packs/README.md) | 6 |
| [study-plans](study-plans/README.md) | 5 |
| [interview-kits](interview-kits/README.md) | 5 |
| [worksheets](worksheets/README.md) | 8 |
| [workflows](workflows/README.md) | 15 |
| [integrations](integrations/README.md) | 12 |
| [automations](automations/README.md) | 12 |
| [evaluations](evaluations/README.md) | 10 |
| [migration-guides](migration-guides/README.md) | 8 |
| [accessibility](accessibility/README.md) | 8 |
| [localization](localization/README.md) | 8 |
| [security-audits](security-audits/README.md) | 10 |
| [cost-models](cost-models/README.md) | 8 |
| [failure-modes](failure-modes/README.md) | 10 |
| [user-journeys](user-journeys/README.md) | 10 |
| [data-exports](data-exports/README.md) | 8 |
| [scripts](scripts/README.md) | 20 |
| [bundles](bundles/README.md) | 10 |
| [benchmarks](benchmarks/README.md) | 10 |
| [governance](governance/README.md) | 10 |
| [onboarding](onboarding/README.md) | 10 |
| [support](support/README.md) | 10 |
| [research-methods](research-methods/README.md) | 10 |
| [quality-assurance](quality-assurance/README.md) | 10 |
| [community](community/README.md) | 10 |
| [lifecycle](lifecycle/README.md) | 10 |
| [memory-design](memory-design/README.md) | 10 |
| [voice-interaction](voice-interaction/README.md) | 10 |
| [privacy-controls](privacy-controls/README.md) | 10 |
| [decision-support](decision-support/README.md) | 10 |
| [tool-use-design](tool-use-design/README.md) | 10 |
| [human-handoff](human-handoff/README.md) | 10 |
| [reliability-engineering](reliability-engineering/README.md) | 10 |
| [knowledge-management](knowledge-management/README.md) | 10 |
| [context-engineering](context-engineering/README.md) | 10 |
| [multi-agent-coordination](multi-agent-coordination/README.md) | 10 |
| [personalization-design](personalization-design/README.md) | 10 |
| [notification-design](notification-design/README.md) | 10 |

| [scheduling-and-reminders](scheduling-and-reminders/README.md) | 10 |

| [file-and-document-handling](file-and-document-handling/README.md) | 10 |

| [media-and-multimodal](media-and-multimodal/README.md) | 10 |

| [device-and-platform-use](device-and-platform-use/README.md) | 10 |

| [search-and-retrieval](search-and-retrieval/README.md) | 10 |

| [task-and-goal-management](task-and-goal-management/README.md) | 10 |

| [email-and-inbox-workflows](email-and-inbox-workflows/README.md) | 10 |

| [writing-and-creativity](writing-and-creativity/README.md) | 10 |

| [coding-and-development](coding-and-development/README.md) | 10 |

| [learning-and-education](learning-and-education/README.md) | 10 |

| [finance-and-budgeting](finance-and-budgeting/README.md) | 10 |

| [travel-and-local-discovery](travel-and-local-discovery/README.md) | 10 |

| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |

Measured counts: recount with `find agents/open-interpreter -type f | wc -l` from the repository root.

## Official links

- [Open Interpreter](https://www.openinterpreter.com/)
- [Open Interpreter CLI](https://www.openinterpreter.com/cli)
- [Open Interpreter on GitHub](https://github.com/openinterpreter/openinterpreter)
- [Terminal models documentation](https://www.openinterpreter.com/docs/terminal/models)
