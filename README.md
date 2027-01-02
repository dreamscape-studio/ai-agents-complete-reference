# AI Agents - Complete - Reference

![AI Agents - Complete - Reference banner](assets/banner.svg)

[![Release](https://img.shields.io/badge/release-v22.0.0-d4af37)](RELEASE-NOTES.md)
[![Licence](https://img.shields.io/badge/licence-MIT-0d1b31)](LICENSE)
[![skills](https://img.shields.io/badge/skills-4216-122540)](skills/README.md)
[![prompts](https://img.shields.io/badge/prompts-1022-122540)](prompts/README.md)
[![templates](https://img.shields.io/badge/templates-1132-122540)](templates/README.md)
[![scripts](https://img.shields.io/badge/scripts-1003-122540)](scripts/README.md)
[![bundles](https://img.shields.io/badge/bundles-143-122540)](bundles/README.md)
[![connectors](https://img.shields.io/badge/connectors-204-122540)](docs/connectors/README.md)
[![examples](https://img.shields.io/badge/examples-173-122540)](examples/README.md)
[![checklists](https://img.shields.io/badge/checklists-140-122540)](checklists/README.md)
[![glossaries](https://img.shields.io/badge/glossaries-100-122540)](glossaries/README.md)
[![decision-trees](https://img.shields.io/badge/decision--trees-100-122540)](decision-trees/README.md)
[![rubrics](https://img.shields.io/badge/rubrics-100-122540)](rubrics/README.md)
[![playbooks](https://img.shields.io/badge/playbooks-60-122540)](playbooks/README.md)
[![case-studies](https://img.shields.io/badge/case--studies-40-122540)](case-studies/README.md)
[![interview-kits](https://img.shields.io/badge/interview--kits-40-122540)](interview-kits/README.md)
[![study-plans](https://img.shields.io/badge/study--plans-40-122540)](study-plans/README.md)
[![troubleshooting](https://img.shields.io/badge/troubleshooting-60-122540)](troubleshooting/README.md)
[![comparisons](https://img.shields.io/badge/comparisons-41-122540)](comparisons/README.md)
[![worksheets](https://img.shields.io/badge/worksheets-60-122540)](worksheets/README.md)
[![message-packs](https://img.shields.io/badge/message--packs-40-122540)](message-packs/README.md)
[![agents](https://img.shields.io/badge/agents-58-122540)](agents/README.md)
[![Unofficial](https://img.shields.io/badge/status-unofficial%20community-fb923c)](#important--unofficial)

<a id="important--unofficial"></a>

> **Important — unofficial.** This is a community reference written from
> practical experience and public sources. It is not the Muse product or any
> other agent product covered here, does not represent Meta or any other maker,
> and contains no internal code, internal system instructions, or private
> data. Everything here is original explanation, examples, and templates, plus
> collected items under permissive licences with full
> [attribution](ATTRIBUTION.md). Where this repo and the official
> documentation conflict, the official source wins.

Muse is Meta's personal agent: each user gets an agent on its own dedicated
computer that persists between conversations and can research, build,
schedule, and act on connected accounts with the user's approval. This repo
collects a dated capability map and a searchable catalog of 64,659 items — structured references for 58 personal AI agents alongside Muse, 4,216 skills, 1,022 prompts, 1,132 templates, 1,003 scripts, 143 bundles, playbooks, case studies, interview kits, study plans, troubleshooting guides, comparisons, worksheets, message packs, checklists, glossaries, decision trees, rubrics, connector guides, examples, and honest limits — in one place.

| [Quick start](#quick-start) | [Skills](skills/README.md) | [Prompts](prompts/README.md) | [Templates](templates/README.md) | [Scripts](scripts/README.md) | [Bundles](bundles/README.md) | [Examples](examples/README.md) |
|---|---|---|---|---|---|---|
| [Agent references](agents/README.md) | [Catalog search](site/index.html) | [Playbooks](playbooks/README.md) | [Troubleshooting](troubleshooting/README.md) | [Worksheets](worksheets/README.md) | [Message packs](message-packs/README.md) | [Comparisons](comparisons/README.md) |
| [Guides](#guides) | [Checklists](checklists/README.md) | [Glossaries](glossaries/README.md) | [Decision trees](decision-trees/README.md) | [Rubrics](rubrics/README.md) | [Connectors](docs/connectors/README.md) | [Limits and safety](docs/06-limits-and-safety.md) |

## Start on the web

- [Searchable catalog](https://dreamscape-studio.github.io/ai-agents-complete-reference/site/) — 64,659 catalogued items, one search box, cost calculator, built on the locked [design system](DESIGN.md).
- [All 58 agents](https://dreamscape-studio.github.io/ai-agents-complete-reference/site/agents/) — one landing page per agent with pricing, skills and comparisons.
- [Pricing compared](https://dreamscape-studio.github.io/ai-agents-complete-reference/site/pricing.html) — dated snapshots, NOT VERIFIED marked.
- [Choose-agent guides](https://dreamscape-studio.github.io/ai-agents-complete-reference/site/guides.html) — 24 use-case shortlists with trial plans.
- [Weekly updates](updates/README.md) — verified changes every week; subscribe by [RSS](site/feed.xml).

## Quick start

1. Read [What is Muse](docs/01-what-is-muse.md) — five minutes.
2. Scan the [capabilities map](docs/02-capabilities-map.md) to learn
   what you can ask for, with status and limits.
3. Pick a ready-made [bundle](#featured-bundles) for your profession or
   situation, or try a complete example from [Workflows](docs/05-workflows.md).
4. Search the whole catalog in your browser at [site/index.html](site/index.html), or from a terminal: `python3 scripts/find_items.py invoice` (add `--type skills` or `--type bundles` to narrow down).
5. Install a whole agent skill pack with one command: `python3 tools/agentref.py install instinct --target ./agent-skills` — or search and compare from the terminal: `python3 tools/agentref.py search invoice`, `python3 tools/agentref.py compare`. See [tools/README.md](tools/README.md) and [packs](packs/README.md).
6. Install skills with the skills CLI: `npx skills add dreamscape-studio/ai-agents-complete-reference --skill red-team` (replace with any skill name; skills live under `skills/` in SKILL.md format).
7. Download a [skill](skills/README.md), [prompt](prompts/README.md),
   [template](templates/README.md), or [script](scripts/README.md) and adapt it.
8. Before any sensitive step, read [Limits and safety](docs/06-limits-and-safety.md).

## What is inside

| Collection | Count | What it is |
|---|---:|---|
| [Agent references](agents/README.md) | 58 | Complete reference per personal AI agent: capabilities, channels, pricing, limits, prompts, templates, checklists, safety, sources (54,116 files) |
| [Guides](docs/01-what-is-muse.md) | 24 | Muse explained area by area |
| [Capability pages](docs/capabilities/README.md) | 78 | One page per capability, with examples and limits |
| [Connector guides](docs/connectors/README.md) | 204 | One guide per service: what connecting enables, tasks, limits |
| [Skills](skills/README.md) | 4216 | Original skills by category and specialty plus collected, attributed skills |
| [Prompts](prompts/README.md) | 1022 | Ready-to-copy prompts with variables and expected outputs |
| [Templates](templates/README.md) | 1132 | Templates for hundreds of document types by category |
| [Scripts](scripts/README.md) | 1003 | Safe, offline, ready-to-use utilities, plus the catalog search tool |
| [Bundles](bundles/README.md) | 143 | Profession and use-case packs with install guides and manifests |
| [Examples](examples/README.md) | 173 | Worked examples and composite multi-capability workflows |
| [Playbooks](playbooks/README.md) | 60 | Step-by-step playbooks with phases and checkpoints |
| [Case studies](case-studies/README.md) | 40 | Fictional educational case studies with lessons |
| [Interview kits](interview-kits/README.md) | 40 | Questions, scoring rubrics, and practical tasks |
| [Study plans](study-plans/README.md) | 40 | Weekly study plans with self-tests |
| [Troubleshooting](troubleshooting/README.md) | 60 | Symptom-first repair guides with safety limits |
| [Comparisons](comparisons/README.md) | 41 | Criteria-based comparison tables; prices are dated snapshots, checked per agent |
| [Worksheets](worksheets/README.md) | 60 | Paper calculators with worked examples |
| [Message packs](message-packs/README.md) | 40 | Ready message sets in six tones |
| [Checklists](checklists/README.md) | 140 | Actionable checklists by profession and situation |
| [Glossaries](glossaries/README.md) | 100 | Specialised glossaries in plain English |
| [Decision trees](decision-trees/README.md) | 100 | Structured choices with criteria and red flags |
| [Rubrics](rubrics/README.md) | 100 | Evaluation rubrics with level descriptors and evidence |
| [Catalog](catalog.json) | 64,659 | Machine-readable index of 64,659 catalogued items; search it at site/index.html or with scripts/find_items.py |
| [Skill packs](packs/README.md) | 58 | One-command installable pack per agent (4,641 deepened skills: worked example, failure modes, verification, safety, capability grounding) via the agentref CLI |
| [agentref CLI](tools/README.md) | 1 | Search, compare pricing/limits, install packs; local or remote mode |
| [Structured data](data/README.md) | 7 | agents, packs, catalog, API index, price history, price changes, skill quality |
| [Runnable examples](examples-runnable/README.md) | 4 | Tested working code over the structured data |
| [Choose-agent guides](guides/choose-agent/README.md) | 24 | Use-case shortlists with one-week trial plans |
| [Pairwise comparisons](comparisons/pairs/README.md) | 1653 | One documented comparison page per agent pair |
| [Use-case packs](packs/use-cases/README.md) | 16 | Complete packs by job, installable with agentref |
| [Data API](docs/data-api.md) | 10 | Static JSON endpoints, price history, RSS feed |
| [Skill quality gate](tools/skill_quality.py) | 8,857 | Automatic structure/depth check, dated snapshot checked 2027-01-01, 8,857 passed, 0 failed |
| [Cost calculator](site/index.html) | 1 | Interactive months/seats/budget calculator on the site |
| [Video scripts](videos/README.md) | 12 | Complete shooting scripts; 12 produced explainer MP4s with subtitles and thumbnails |
| [Roadmap](ROADMAP.md) | 1 | Direction, non-goals, contribution routes |

![Skills by category](assets/skills-by-category.svg)

<details>
<summary><strong>Skills by category — grouped table (47 categories, single-skill categories aggregated)</strong></summary>

| Category | Skills |
|---|---:|
| automation | 75 |
| business | 78 |
| careers-deep | 200 |
| collected | 18 |
| content | 96 |
| creative-deep | 200 |
| data | 142 |
| design | 73 |
| development | 148 |
| development-deep | 314 |
| education | 101 |
| finance | 70 |
| home-family-deep | 200 |
| humanities | 100 |
| industries-deep | 200 |
| languages-frameworks | 200 |
| marketing | 68 |
| media | 67 |
| personal | 73 |
| platforms-tools | 200 |
| productivity | 78 |
| professions | 339 |
| regions-life | 200 |
| research | 98 |
| sciences | 100 |
| skills | 16 |
| specialties | 328 |
| sports-arts | 100 |
| studio-methods | 20 |
| thinking-methods | 14 |
| tools-deep | 200 |
| trades-local | 100 |

Full searchable index: [skills/README.md](skills/README.md).

</details>

## Personal AI agent references

Complete references for 58 personal AI agents besides Muse, each with
overview, capabilities, channels and integrations, pricing and limits,
getting started, original prompts, templates and checklists, safety and
privacy, and sources — checked 2026-12-25 to 2027-01-02, with NOT VERIFIED marked
where official sources could not confirm a claim. GitHub stars are
reported only where an official public product repository exists; see
each reference for its dated count.

[All 58 agent references](agents/README.md): Aider, AnythingLLM, Ask Proxy, Bee, Big-AGI, Boardy, Boski, Caddy, Comma, Delphi, Doti, Fambot, Folk, Fyxer, Gemini Spark, Genspark, goose, GPT4All, Granola, Grok Bot, Hark Pro, Instinct, Jan, Khoj, Leon, Letta, LibreChat, Lindy, LM Studio, LocalAI, Manus, Martin, Maverick, NextChat, Ohai, Ollama, Ollie, Open Interpreter, Open WebUI, OpenAI dots, OpenClaw, Orbits, Pally, Personal.ai, Pi, Poke, PrivateGPT, rabbit OS3, Reclaim, Rene, SillyTavern, Simular Sai, szn, Tomo, Town, OpenHands, AutoGPT, CrewAI.

## Featured bundles

Start from a pack built for your work; every bundle lists its exact files in
its manifest. All 143 bundles: [bundles/README.md](bundles/README.md).

| Bundle | Contents |
|---|---|
| [developer](bundles/developer/README.md) | [manifest](bundles/developer/MANIFEST.md) |
| [researcher](bundles/researcher/README.md) | [manifest](bundles/researcher/MANIFEST.md) |
| [content-creator](bundles/content-creator/README.md) | [manifest](bundles/content-creator/MANIFEST.md) |
| [student](bundles/student/README.md) | [manifest](bundles/student/MANIFEST.md) |
| [business-owner](bundles/business-owner/README.md) | [manifest](bundles/business-owner/MANIFEST.md) |
| [personal-automation](bundles/personal-automation/README.md) | [manifest](bundles/personal-automation/MANIFEST.md) |
| [agent-team](bundles/agent-team/README.md) | [manifest](bundles/agent-team/MANIFEST.md) |
| [dentist-admin](bundles/dentist-admin/README.md) | [manifest](bundles/dentist-admin/MANIFEST.md) |
| [cafe-owner](bundles/cafe-owner/README.md) | [manifest](bundles/cafe-owner/MANIFEST.md) |
| [novelist](bundles/novelist/README.md) | [manifest](bundles/novelist/MANIFEST.md) |
| [remote-worker](bundles/remote-worker/README.md) | [manifest](bundles/remote-worker/MANIFEST.md) |
| [first-home-buyer](bundles/first-home-buyer/README.md) | [manifest](bundles/first-home-buyer/MANIFEST.md) |

## Guides

<details>
<summary><strong>All 24 guides</strong></summary>

| Guide | Covers |
|---|---|
| [01 — What is Muse](docs/01-what-is-muse.md) | Definition, surfaces, models, subscription |
| [02 — Capabilities map](docs/02-capabilities-map.md) | Full inventory, status, and limits |
| [03 — Skills](docs/03-skills.md) | What skills are, how to use and build them |
| [04 — Connectors](docs/04-connectors.md) | Connectors and linked accounts |
| [05 — Workflows](docs/05-workflows.md) | Complete examples, from request to result |
| [06 — Limits and safety](docs/06-limits-and-safety.md) | Limits, approvals, privacy |
| [07 — FAQ](docs/07-faq.md) | Frequently asked questions, short answers |
| [08 — Models and plans](docs/08-models-and-plans.md) | Publicly documented facts only |
| [09 — Surfaces](docs/09-surfaces.md) | Web / mobile / Mac / Windows / messaging / Chrome |
| [10 — Paired devices](docs/10-paired-devices.md) | Paired devices and the home |
| [11 — Feed and Ideas](docs/11-feed-and-ideas.md) | Feed and Ideas |
| [12 — Goals and tracking](docs/12-goals-and-tracking.md) | Goals and tracking |
| [13 — Spaces and library](docs/13-spaces-and-library.md) | Spaces, library, and documents |
| [14 — Wallet and payments](docs/14-wallet-and-payments.md) | Wallet, payments, and purchases |
| [15 — Voice and calls](docs/15-voice-and-calls.md) | Voice, calls, and messages |
| [16 — Privacy, vault, approvals](docs/16-privacy-vault-approvals.md) | Privacy, vault, and approvals |
| [17 — Scheduling and proactivity](docs/17-scheduling-and-proactivity.md) | Scheduling, watching, and proactivity |
| [18 — Agent network](docs/18-agent-network.md) | Agent network and connections |
| [19 — Skills by category](docs/19-skills-by-category.md) | Skills, category by category |
| [20 — Connectors by category](docs/20-connectors-by-category.md) | Connectors, category by category |
| [21 — Tools by domain](docs/21-tools-by-domain.md) | Tools, domain by domain |
| [22 — Media limits](docs/22-media-limits.md) | Media limits |
| [23 — Troubleshooting](docs/23-troubleshooting.md) | Troubleshooting |
| [24 — Glossary](docs/24-glossary.md) | Glossary |

Plus [78 per-capability pages](docs/capabilities/README.md),
[204 per-service connector guides](docs/connectors/README.md) and the
[collection report](docs/collection-report.md) documenting what was accepted
and rejected, and why.

</details>

## Library indexes

<details>
<summary><strong>Every index</strong></summary>

- [Agent frameworks](docs/frameworks/README.md) — frameworks for building agents, starting with Google ADK for TypeScript
- [Agent ecosystem](docs/ecosystem/README.md) — 21 protocol, model, harness, chat-client, private-RAG, tool and transport references (A2A, AG-UI, Orca, iroh, ast-grep and more), licence-verified, checked 2026-12-31 to 2027-01-02
- [Agent references index](agents/README.md) — 58 personal AI agents, 54,116 files
- [Skills index](skills/README.md) — every skill by category
- [Prompts index](prompts/README.md) — 1022 ready-to-copy prompts by category
- [Templates index](templates/README.md) — every template by category
- [Scripts index](scripts/README.md) — every script by category
- [Bundles index](bundles/README.md) — 143 profession and use-case packs
- [Examples](examples/README.md) — 173 worked and composite workflows
- [Checklists](checklists/README.md) — 140 checklists by profession and situation
- [Glossaries](glossaries/README.md) — 100 specialised glossaries
- [Decision trees](decision-trees/README.md) — 100 structured choices
- [Rubrics](rubrics/README.md) — 100 evaluation rubrics
- [Connector guides](docs/connectors/README.md) — 204 services, one guide each
- [Capability pages](docs/capabilities/README.md) — 78 pages
- [Attribution](ATTRIBUTION.md) — source, author, and licence for every
  collected item

</details>

## Repository structure

![Repository structure](assets/structure-v22.svg)

![Growth by release](assets/growth-v22.svg)

## Quality checks

Every push and pull request runs the same check you can run locally:

```bash
python3 scripts/dev/verify_repo.py
```

It verifies internal links, English-only content, licence and attribution
headers on collected skills, and that the counts in the badges above match
the real files. Counts in this README are therefore measured, not claimed.

## Contributing, support, and security

- [CONTRIBUTING.md](CONTRIBUTING.md) — rules and how to add content
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — community standards
- [SUPPORT.md](SUPPORT.md) — where to ask what
- [SECURITY.md](SECURITY.md) — reporting security problems
- [CHANGELOG.md](CHANGELOG.md) and [RELEASE-NOTES.md](RELEASE-NOTES.md) —
  version history; current release **v22.0.0**
- [GROWTH.md](GROWTH.md) — how the library keeps growing with licence and
  quality checks
- [GITHUB-SETUP.md](GITHUB-SETUP.md) — publishing settings, topics, and the
  social preview image

## Licence

MIT is the licence for the original content in this repo; see
[LICENSE](LICENSE). Collected items keep their original permissive licences —
see [ATTRIBUTION.md](ATTRIBUTION.md).

## Community, videos and partnerships

- [Community](community/README.md): contributor ladder, reviewing guide,
  first tasks and a community health check.
- [Videos](videos/README.md): 12 produced explainer videos with subtitles,
  thumbnails and a 12-day content plan.
- [Partnerships](partnerships/README.md): partner criteria, disclosed
  outreach templates, list-rules checklist and tracking log.

## Official sources

- Official site: https://muse.ai
- This repo does not replace the official documentation inside the product.
