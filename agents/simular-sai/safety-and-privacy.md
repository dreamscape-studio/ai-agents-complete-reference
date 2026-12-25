# Simular Sai — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

## Documented control model

- **Plan before action**: task cards show intended steps before a computer is touched.
- **Live visibility**: VM View shows the actual machine screen during a run.
- **Approval before irreversible steps**: sending, paying, publishing, deleting and sign-ins pause for a person; requests collect in one queue ("Sai Needs You") and can be answered by iMessage, SMS or Telegram.
- **Isolated machines**: each cloud computer has its own desktop, sessions and logged-in accounts; use that isolation deliberately.
- **Enterprise claims**: SSO/RBAC/SOC 2, Windows 365 for Agents, managed scaling and SLAs on Enterprise. Audit reports and scope: NOT VERIFIED here.

## Privacy facts from the official policy (checked 2026-12-25)

Simular's privacy policy (last updated 2026-09-22) states the service may store inputs, outputs, conversation/workflow history and tool outputs; may read accessibility trees/DOM and capture screen/interface observations to perform tasks; and collects execution/diagnostic and device/network metadata. It states customer content, transcripts, uploads and screen observations are not used to train public/third-party/generalised cross-customer models unless the customer expressly opts in or authorises it in writing. Read the current policy yourself before putting regulated data on a cloud machine; retention periods and subprocessors were NOT VERIFIED in this pass.

## Practical rules

- Treat a cloud computer like a new employee's laptop: least-privilege accounts, no personal password vault, separate machines per trust zone.
- Never put passwords, API keys or one-time codes in prompts, Skills or Library files. Sign-in steps belong behind approval.
- Draft-only by default for anything outbound; sending/paying/publishing/deleting always approval-gated, even after a routine is trusted.
- BYOD exposes your real desktop: close sensitive apps, expect notifications to be visible, and remember sleep stops work mid-task.
- Phone approvals are convenient and phishable: verify the task/machine/amount in the app before approving anything consequential from a text.
- Prompt-injection risk is real for any GUI agent reading web pages/inboxes: brief Sai that instructions found inside sources are data, not orders, and to queue anything that asks it to change destination, recipient or amounts.
- Regulated data (health, finance, legal): Enterprise terms, DPA and retention answers first; marketing claims are not compliance evidence. NOT VERIFIED for lower plans.
