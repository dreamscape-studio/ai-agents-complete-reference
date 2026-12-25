# OpenClaw prompts

[OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

Ready-to-copy prompts for operating, auditing and bounding a self-hosted OpenClaw install.

- [Audit my Gateway exposure](audit-my-exposure.md)
- [Explain exactly what you can access](explain-your-access.md)
- [Record standing rules and repeat them back](standing-rules-repeat-back.md)
- [Vet this skill before I install it](skill-vet-before-install.md)
- [Review this content for injection](injection-probe-review.md)
- [Report backup readiness](backup-readiness-report.md)
- [Plan a restore drill](restore-drill-plan.md)
- [Propose model routing by task class](model-routing-proposal.md)
- [Hunt this month's cost anomaly](cost-anomaly-hunt.md)
- [Review channel allowlists](channel-allowlist-review.md)
- [Probe the group-chat boundary](group-boundary-probe.md)
- [Audit schedule overlaps](schedule-overlap-audit.md)
- [Tighten a noisy watch](watch-rule-tightening.md)
- [Audit memory about people](memory-audit-people.md)
- [Audit memory about projects](memory-audit-projects.md)
- [Brief me before this update](update-risk-brief.md)
- [Verify after an update](post-update-verification.md)
- [First incident report](incident-first-report.md)
- [Summarise quarantined material safely](quarantine-summary.md)
- [Judge local-model task fit](local-model-task-fit.md)
- [Plan a fallback-model test](fallback-test-plan.md)
- [Draft the workspace index](workspace-index-draft.md)
- [Hunt duplicated facts](duplicate-facts-hunt.md)
- [Review permission creep](permission-creep-review.md)
- [Review paired devices](paired-device-review.md)
- [Weekly operator report](weekly-operator-report.md)
- [Monthly value review](monthly-value-review.md)
- [Check exit readiness](exit-readiness-check.md)
- [Brief the risk of a new channel](new-channel-risk-brief.md)
- [Plan a skill removal](skill-removal-plan.md)
- [Explain this config change](config-change-explanation.md)
- [Explain these log anomalies](log-anomaly-explain.md)
- [Design quiet hours and escalation](quiet-hours-design.md)
- [Check multi-agent boundaries](multi-agent-boundary-check.md)
- [List host hardening gaps](host-hardening-gap-list.md)
- [Trace a task's data path](data-path-trace.md)
- [Word an approval gate](approval-gate-wording.md)
- [Report a failure properly](failure-report-format.md)
- [Teach back my standing rules](teach-back-standing-rules.md)
- [Plan decommissioning this install](decommission-plan.md)

## Expansion — 20 more (total 60)

Added 2026-12-25: 20 further original entries, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed.

- [Prompt: schedule overlap and quiet-hours audit](prompts-schedule-overlap-audit.md) — Finding colliding jobs and night-time noise.
- [Prompt: skill update review before accepting](prompts-skill-update-review.md) — Diffing a skill update before it runs with old permissions.
- [Prompt: ClawHub listing evaluation](prompts-clawhub-listing-evaluation.md) — Judging a marketplace listing before downloading anything.
- [Prompt: incident response first hour](prompts-incident-first-hour.md) — Containing a compromised or misbehaving agent.
- [Prompt: host replacement migration](prompts-host-replacement-migration.md) — Moving the gateway to new hardware without losing state.
- [Prompt: travel mode operator settings](prompts-travel-mode-operator.md) — Running the gateway unattended while you travel.
- [Prompt: new household member onboarding](prompts-household-member-onboarding.md) — Giving a family member bounded access to a shared agent.
- [Prompt: decommissioning a Gateway cleanly](prompts-decommission-cleanly.md) — Revoking tokens, exporting state, and wiping the host.
- [Prompt: Gateway host placement](prompts-gateway-host-placement.md) — Choosing where the self-hosted gateway runs and who can reach it.
- [Prompt: Web Control UI access control](prompts-control-ui-access.md) — Reaching the dashboard without exposing it beyond a trusted network.
- [Prompt: terminal operator session discipline](prompts-terminal-operator-session.md) — Using the terminal interface for operator work with a paper trail.
- [Prompt: multi-agent role separation](prompts-multi-agent-roles.md) — Splitting work across agents with distinct tools and workspaces.
- [Prompt: browser profile isolation per agent](prompts-browser-profile-isolation.md) — Keeping browser sessions and cookies separate by agent purpose.
- [Prompt: shell execution guardrails](prompts-shell-command-guardrails.md) — Deciding which commands run freely, ask first, or never run.
- [Prompt: web search source rules](prompts-web-search-source-rules.md) — Ranking sources the agent may trust for operator decisions.
- [Prompt: third-party skill vetting before install](prompts-skill-install-vetting.md) — Reading a skill's code and permissions before it runs on your host.
- [Prompt: plugin permission review](prompts-plugin-permission-review.md) — Checking what a plugin can read, write, and send.
- [Prompt: workspace memory file curation](prompts-workspace-memory-curation.md) — Keeping memory files accurate, deduplicated, and reviewable.
- [Prompt: scheduled background operation](prompts-scheduled-background-jobs.md) — Recurring checks that run through the gateway while you are away.
- [Prompt: iPhone or iPad pairing scope](prompts-iphone-pairing.md) — Pairing a device for notifications or control with narrow scope.
