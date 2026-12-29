# Developer connectors

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Developer connectors link tools such as GitHub and similar services, so Muse can search repositories, read issues and pull requests, review code, and prepare changes in context. They complement local file and code work: the connector sees the hosted project, the workspace holds your working copy.

## What you can ask

- "Summarize open issues in this repository and group them by theme."
- "Review this pull request and list blocking problems separately from suggestions."
- "Find where this function is used across the repo and explain the impact of changing it."
- "Draft an issue from this bug report with reproduction steps."
- "Check whether the tests passed on the latest commit and what failed."
- "Prepare a changelog from merged pull requests since the last release."

## How it works

- You connect the account and choose which repositories or organizations are in scope.
- Muse reads code, issues, and history through the connector, and can prepare branches, comments, or pull requests for your approval.
- Merging, releasing, and changing repository settings are consequential actions that stay gated.

## Limits and approvals

- Connector access should be scoped to the repositories you actually work on; broad access widens the blast radius of mistakes.
- Secrets must never be committed, pasted into issues, or shared through connector actions; rotate any secret that leaks.
- Automated comments and reviews represent you; approve tone and content before posting to other people's projects.
- Private repository content is confidential; do not copy it into public places or other accounts.

## Tips

- Start read-only and add write access per repository as needed.
- Ask for review findings ordered by severity, with file and line references.
- Keep branch protection and required reviews on, even when an agent prepares the change.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
