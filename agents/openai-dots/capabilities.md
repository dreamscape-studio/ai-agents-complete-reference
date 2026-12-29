# OpenAI dots — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | **Capabilities** | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. OpenAI writes the product name in lowercase: dots; one agent is a dot.


Documented capabilities only, checked 2026-12-25. Vendor claims are reported
as documented claims, not independently tested performance.

## Core model: responsibility, not questions

A dot holds a goal over time, decides next steps, uses tools, and checks in
when a decision needs you. It can run several projects at once and carry
context across channels. You name your primary dot at setup; OpenAI says
teams of dots are a future direction, and adding more dots or scaling output
(speed or monthly work) is planned — current availability of extra personal
dots beyond one per member is NOT VERIFIED.

## Execution surface

- **Own cloud computer and browser.** Browse, analyse, create files, run
  tools in a sandboxed workspace isolated from other users; you can open the
  computer to inspect work, take over the browser, and return control.
- **Optional local computer.** Off by default; connect through the ChatGPT
  desktop app, confirm access, revoke later. Enables local files, local
  skills, Work/Codex tasks, and your local browser when the cloud browser is
  blocked. The computer must stay online with the app open.
- **Connected apps via plugins.** Over 4,000 apps claimed at launch through
  the plugin ecosystem. Permissions are shared with ChatGPT, ChatGPT Work,
  and Codex and managed in Settings > Plugins. Read permission does not imply
  write/send permission.
- **Delegation.** A dot can start or manage ChatGPT Work and Codex tasks,
  including Codex cloud environments you created first. Those tasks count
  toward the usual Work/Codex usage limits; plain conversation with the dot
  does not count toward ChatGPT usage limits.
- **Secure sign-in.** For supported sites, saved passwords (including
  1Password on Plus/Pro/Business, or ChatGPT Password Manager) can be filled
  without exposing the password to the model. Never paste passwords or codes
  into the conversation.

## Continuity and proactivity

- **Memory.** Starts from ChatGPT memory, then forms its own memories,
  including from connected apps. Deleting the dot starts deletion of its own
  saved memories; disconnecting an app does not erase what it already learned.
- **Proactive research.** When you are not actively working with it, the dot
  reviews connected apps with read-only tools, saves private notes, and may
  suggest help. In that mode it cannot send messages, change app content, or
  control a browser/computer; follow-up actions follow the normal rules.
- **Scheduled work.** Reminders and recurring checks you ask for; review in
  Activity or Scheduled, pause/resume individual tasks. Pausing the dot does
  not necessarily stop separate Work/Codex or independently scheduled tasks.
- **Learning from feedback.** Preferences and standards are learned from
  conversations, connected apps, and your edits/corrections.

## Documented example workloads

Price-match refund after a purchase drops in price (with your approval);
flagging a home listing that fits budget and pet rules; spotting a volunteer
schedule gap; catching a bill increase; building a portfolio site and then
watching for clients; turning customer feedback into scoped, tested pull
requests with videos; revising launch materials as scope changes; rerunning
research analysis as new data arrives; updating a sales proposal as
requirements shift; turning interview transcripts into clips, show notes, and
draft posts; weekly revenue reviews; triaging customer feedback; preparing
invoices after approval. These are OpenAI's examples, not guarantees.

## Meetings (limited rollout)

Meeting notes using your computer's microphone/system audio (the dot does not
join as a participant), saved privately in ChatGPT Space, are rolling out to
eligible Business and Enterprise users in the macOS desktop app; Enterprise
admins must enable it. You must get participants' permission. Availability on
Plus/Pro or Windows is NOT VERIFIED.

## Specialist dots (preview)

For organizations: a dot with its own identity, credentials, and system
access for a defined responsibility (early internal/pilot areas named:
procurement, invoice processing, email marketing, customer support,
commercial contracting), with focused enterprise pilots and planned Microsoft
Agent 365 governance integration. General availability, pricing, and
self-serve setup are NOT VERIFIED.

## How to delegate well

1. State the outcome, the evidence that proves it, and what "good" looks like.
2. Name the sources it may use and the apps it may change; everything else is read-only or off-limits.
3. Set the approval line before connecting apps: draft freely, ask before sending, spending, deleting, or sharing.
4. Ask for a first small deliverable and review it in Activity before widening scope.
5. Correct in the affected task; each task has its own conversation and does not automatically receive every other conversation.
