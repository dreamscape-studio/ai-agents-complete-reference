# Simular Sai — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

## What it is

Sai, by Simular Inc., is a computer-use agent (vendor term: "robosecretary") that operates a real computer through its graphical interface — seeing the screen, clicking, typing, and moving between browsers, desktop apps, files and terminals — rather than only calling APIs. You describe work in plain language; Sai plans it, shows a task card for approval, runs it on a cloud computer or your own Mac/Windows device, pauses before sensitive steps, and returns finished work with artifacts and a run history. Recurring work can be turned into scheduled routines, and several tasks/machines can run in parallel as a small fleet.

| Field | Detail |
|---|---|
| Official name | Sai (also "Sai by Simular"); company Simular Inc. |
| Type | Hosted computer-use agent / autonomous computer, plus Sai API for developers |
| Runs on | Dedicated Windows or Linux cloud computer, or your own Mac or Windows device (BYOD); no macOS cloud computer documented |
| Control | Live VM View, task-card plan approval, approval queue ("Sai Needs You"), approvals/results by iMessage, SMS or Telegram |
| GitHub | No official public Sai product repository found; Simular's related open-source framework Agent S is public (13,338 stars, Apache-2.0, checked 2026-12-25) — that is not the Sai product |
| Checked | 2026-12-25 |

## Documented capabilities at a glance

- GUI operation of apps/websites/admin consoles with no API, across the whole desktop
- Parallel dispatch across several private cloud computers, each with its own sessions/accounts
- Scheduled routines from a plain-language description; "Set as recurring" on a proven task
- Reusable, team-shareable Skills and one-click tool connections under Abilities
- Completed Tasks with Summary, Artifacts, History and Chat; Library of uploads/outputs
- Model choice claims: mixture of frontier/specialist models, own key/open-weight/on-prem options (vendor-reported; plan availability NOT VERIFIED)
- Developer surface: Sai API (REST), Python/TypeScript SDKs, MCP server `@simular-ai/sai-mcp`

## Benchmarks (vendor-reported)

Simular reports OSWorld 2.1 partial score 77.3% on a single run (79.38%/79.4% counting repeated runs), 41.7% binary score, average $14.34 per task (published 2026-10-02), and OSWorld 2.0 partial 73.0%, binary 28.25%, $15.70 per task on 108 long-horizon tasks. Partial score is not task success: the binary figure is the stricter completion rate. See [capabilities.md](capabilities.md) for how to read these numbers.

## Strengths

- Reaches legacy/no-API desktop software, not just browser tabs
- Cloud machines keep working with your laptop closed; BYOD avoids computer-time charges
- Approval-before-irreversible design with a single queue instead of mid-run interruptions
- Free Explore tier with daily credits for a real trial on a Windows cloud computer

## Honest limits

- Paid entry is $50/month; the free daily credit amount is NOT VERIFIED (not published on pages checked)
- Binary OSWorld completion (~42% vendor-reported) shows long tasks still often need human rescue
- Own-device runs need the Sai Agent installed, running, and the machine awake
- Unlimited ($500/month) is fair-use, one workspace, and may shift to an efficiency-optimized mode under heavy use
- Credit expiry, top-up pricing and fair-use thresholds: NOT VERIFIED

## In this section

- [Capabilities](capabilities.md) · [Channels and integrations](channels-and-integrations.md) · [Pricing and limits](pricing-and-limits.md) · [Getting started](getting-started.md)
- [Prompts](prompts.md) · [Templates](templates.md) · [Checklists](checklists.md) · [Safety and privacy](safety-and-privacy.md) · [Sources](sources.md)
- Item libraries: [skills](skills/README.md) · [prompts](prompts/README.md) · [templates](templates/README.md) · [scripts](scripts/README.md) · [bundles](bundles/README.md) · [examples](examples/README.md) · [checklists](checklists/README.md) · [glossaries](glossaries/README.md) · [decision-trees](decision-trees/README.md) · [rubrics](rubrics/README.md) · [playbooks](playbooks/README.md) · [case-studies](case-studies/README.md) · [comparisons](comparisons/README.md) · [troubleshooting](troubleshooting/README.md) · [message-packs](message-packs/README.md) · [study-plans](study-plans/README.md) · [interview-kits](interview-kits/README.md) · [worksheets](worksheets/README.md)

## Official links

- [Sai](https://www.sai.work/) · [Pricing](https://www.sai.work/pricing) · [App](https://sai.simular.ai/)
- [Simular](https://www.simular.ai/) · [Academy guides](https://academy.simular.ai/guides) · [Sai API platform](https://platform.simular.ai/)
