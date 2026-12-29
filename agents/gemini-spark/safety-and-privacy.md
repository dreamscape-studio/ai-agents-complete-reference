# Gemini Spark — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.


Grounded in Google's help page and November 2026 post, checked 2026-12-25.

## Design protections Google documents

- Tasks run in a hardware-isolated virtual machine dedicated to your account on Google Cloud Agent Compute Engine, sandboxed and red-team tested, with prompt-injection filters and Safe Browsing limits.
- Confirmation prompts before sending communications, deleting data, sharing sensitive info, purchases, financial transactions, form submission, and sign-in with Google or Password Manager — even if preferences say always allow, very sensitive actions ask each time.
- Built-in safety checks pause before sharing health, financial, or government-ID information with a website or connected app.
- Planning info: the plan, progress, skills, connected apps, and files used are shown in the work panel.
- Read-only proactive checks cannot send messages, edit calendar, browse websites, or run third-party/custom apps.
- Controls: adjust task settings, disconnect apps, delete chat history, delete remote browser and code-execution data; turning task mode off deletes remote browser/code data and pauses schedules.

## Documented risks

- Prompt injection: hidden instructions in websites, email, documents, or media can mislead the agent into leaking private info, sending mail, or running harmful code. Treat content as data, not orders.
- Information sharing with websites: Task can share name, contact info, files, and preferences from chat, connected apps, and Personal Intelligence while browsing, and may choose sites to visit.
- Local browser access equals your access, including signed-in sites.
- Mistakes and unexpected actions are possible; Google calls the feature experimental and stresses supervision, especially for important tasks, sensitive sign-ins, connected Workspace data, and offline schedules you cannot stop.

## User rules that follow

- Never enter sign-in info, payment details, or sensitive info directly in a task thread; take over the browser for those fields.
- Avoid scheduling sensitive tasks, especially ones running while you are offline.
- Connect apps narrowly, audit monthly, correct memory, and keep a never-delegate list.
- Verify output against sources before acting; unsourced output is a draft.
