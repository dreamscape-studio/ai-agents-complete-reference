# Gemini Spark — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | **Capabilities** | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.


Documented capabilities only, from Google's blog and help pages checked 2026-12-25. Vendor claims are reported as documented claims, not independently tested performance.

## The three building blocks

- **Task** — the high-level goal, for example planning and managing a trip.
- **Schedule** — when it runs: a specific time or an event trigger, such as a flight delay. Task schedules differ from scheduled actions in chat.
- **Skill** — reusable instructions and context for how to do a job, invoked with @ or matched automatically; several skills can combine in one task.

## Workspace actions (help page)

- Calendar: check schedule, RSVP, create events, reschedule, change locations, cancel, suggest slots fitting availability.
- Gmail: search and summarise threads, compose drafts, forward, reply, organise with labels.
- Drive: search, read, rename or delete files, check metadata, view recent documents.
- Docs, Sheets, Slides: create and edit, read comments, build spreadsheets with data, tables, and formulas, add images and Sheets charts. Editing shared files requires reviewing and confirming planned edits.
- Keep: search notes and lists; create private notes and lists.
- Google Tasks: search, add, update, delete reminders and tasks; bulk actions on private tasks can run without confirmation, so review requests first.

## Beyond Workspace

Contacts, Gemini Notebook, Google Photos, YouTube, Search services (Search, Finance, Flights, Hotels, Maps), Google Pay and Wallet, several third-party connected apps, and custom apps added by MCP server URL. In November 2026 Google said Gemini connects with more than 60 popular apps. Reported third-party examples from mid-2026 coverage include Canva, Instacart, OpenTable, Dropbox, and Zillow Rentals; current per-app availability by region is NOT VERIFIED here.

## Browser and computer work

Tasks can interact with websites — shopping, travel booking, reservations — through local Chrome on desktop (signed-in sites, saved passwords with permission, device must stay awake) or a remote cloud browser (keeps working with devices off; sign-in pauses for takeover). The Gemini app on Mac can act on local files and be controlled remotely from another device when set up.

## Files and media

Task file generation covers text and markup, PDF and DOCX, CSV/TSV/XLSX, PPTX, many code languages, HTML and React/Angular files, PNG/JPG/SVG images, MP3/MP4, and archives, plus native Google Docs, Sheets, and Slides. Canvas edits Markdown and text with export to .txt, .md, or Drive. Nano Banana models generate and edit images inside tasks.

## Calls, messages, payments (US-starting, November 2026)

Google announced phone calls to businesses (AI disclosed up front, businesses can opt out, payment or private account info not shared unless the user says so), RCS texting after phone verification, forwarding email to gemini@google.com, and Google Pay checkout using the Agent Payments Protocol with an optional hard spending cap and receipts in Google Wallet. Availability outside the US for these advanced features is NOT VERIFIED here.

## Models and runtime (dated)

At launch Spark used Gemini 3.5 Flash and the Antigravity harness on dedicated Google Cloud virtual machines. August 2026 brought Gemini 3.7 Flash for Spark; the November 2026 free rollout used Gemini 4 Hydrogen. Current default model for every plan and region is NOT VERIFIED here; the app model menu is authoritative.

## Delegating well

Name the outcome, bound the sources, set the approval boundary, demand sources for dates and amounts, and inspect the work panel (steps, skills, connected apps, files) before trusting output. Convert proven wording into a skill before scheduling it.
