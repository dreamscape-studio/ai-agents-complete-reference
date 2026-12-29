# Subagents and workflows

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Large work can be split across subagents: focused helpers that each take one bounded piece, such as researching one option, reviewing one file, or drafting one section, while the main agent coordinates and integrates. A workflow goes further and writes the plan as repeatable steps, so the same multi-stage job can run again the same way.

## What you can ask

- "Research these five suppliers in parallel and give me one comparison table with sources."
- "Have one agent draft the report and a different one review it for errors before you show me."
- "Split this migration into independent pieces, assign each piece, and merge only what passes tests."
- "Turn this weekly reporting process into a repeatable workflow I can run again."
- "Check each of these ten documents for the same compliance issue and summarize by severity."
- "Explore three design directions at once and show me the strongest parts of each."

## How it works

- The main agent breaks the job into independent, bounded tasks with clear inputs, outputs, and stop conditions, then runs them in parallel where they do not conflict.
- Results come back as reports with evidence; the coordinator checks them, resolves conflicts, and integrates into one deliverable.
- Work that edits the same file or depends on an earlier result should be serialized, with one owner for integration.

## Limits and approvals

- Parallelism is not free: coordination costs time and allowance, and splitting a small task can make it slower.
- Subagents should not independently send messages, spend money, publish, or touch accounts; sensitive steps return to you through the main agent.
- A subagent report is a claim, not proof; important results need tests, sources, or a second review.
- Depth is limited: helpers cannot endlessly spawn their own helpers.

## Tips

- Ask for the split before the run: who does what, what each returns, and who integrates.
- Require evidence in every report: files changed, tests run, sources used, and what was not checked.
- Use parallel agents for breadth (many options) and a single careful pass for depth (one hard problem).

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
