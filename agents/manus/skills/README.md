# Manus skills

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

60 original skills written for Manus: a hosted general
autonomous task agent with a cloud sandbox/computer, desktop app and API,
metered in credits. Each entry is specific to long multi-step research and
build tasks, credit budgeting or deliverable review - no name-swapped filler.

- [Scope a Wide Research run](wide-research-scoping/SKILL.md) - turning a vague question into parallel research lanes with explicit exclusions, date windows and source types before any credits are spent
- [Triage Wide Research sources](wide-research-source-triage/SKILL.md) - sorting a large returned source set into primary, secondary and promotional material and discarding duplicates that trace to one origin
- [Plan a credit budget](credit-budget-planning/SKILL.md) - allocating a finite credit pool across research, build and revision phases so a long task cannot consume the month in its first hour
- [Decompose a long multi-step task](task-decomposition-long-runs/SKILL.md) - splitting an hours-long autonomous run into independently reviewable stages with inputs and outputs named for each stage
- [Design checkpoints for autonomous runs](checkpoint-design/SKILL.md) - placing human approval gates at the points where Manus would spend credits, contact people, publish or overwrite work
- [Write a deliverable specification](deliverable-spec-writing/SKILL.md) - specifying format, length, structure, naming and acceptance tests so the finished artefact can be judged without taste arguments
- [Write a research brief](research-brief-writing/SKILL.md) - framing the decision the research must inform, the options under consideration and what evidence would change the choice
- [Run a competitor landscape scan](competitor-landscape-scan/SKILL.md) - mapping named competitors on the same dimensions, from their own published material, with dates attached to every claim
- [Size a market with sources](market-sizing-with-sources/SKILL.md) - building a top-down and bottom-up estimate that expose their assumptions instead of hiding them inside one confident number
- [Synthesise a literature review](literature-review-synthesis/SKILL.md) - grouping studies by method and finding, flagging contradictions and separating consensus from single-study results
- [Delegate data cleaning safely](data-cleaning-delegation/SKILL.md) - handing Manus a copy of messy data with rules for duplicates, missing values and outliers, while the original stays untouched
- [Review a spreadsheet analysis](spreadsheet-analysis-review/SKILL.md) - checking formulas, ranges and pivot logic in a workbook Manus produced, rather than trusting the totals it displays
- [Review chart choices](chart-selection-review/SKILL.md) - matching chart type to the comparison being made and rejecting truncated axes, dual-axis tricks and cherry-picked windows
- [Build a slide deck from raw data](slide-deck-from-data/SKILL.md) - turning analysis into a deck where each slide carries one claim, its evidence and its caveat, in that order
- [Edit a long report's structure](report-structure-editing/SKILL.md) - reordering a draft so conclusions precede evidence, appendices hold method detail and repetition is cut rather than moved
- [Brief a small web app build](web-app-briefing/SKILL.md) - describing users, core flows, data model and non-goals tightly enough that an autonomous build does not invent a product
- [Review Figma-to-code output](figma-to-code-review/SKILL.md) - comparing a generated implementation against the design frame by frame: spacing, states, breakpoints and missing interactions
- [Brief a mobile app prototype](mobile-app-prototype-brief/SKILL.md) - scoping a prototype to the one journey that must be tested on a real device, with test-build distribution decided in advance
- [Brief a game prototype](game-prototype-brief/SKILL.md) - defining the core loop, win/lose conditions and the smallest playable slice before asking for a build
- [Design API-driven tasks](api-task-design/SKILL.md) - planning programmatic task submission with idempotency, polling or callbacks, error handling and per-task credit accounting
- [Design scheduled automations](automation-scheduling-design/SKILL.md) - choosing cadence, trigger conditions and silence rules so a recurring automation reports change instead of noise
- [Design Mail Manus email triggers](email-trigger-design/SKILL.md) - defining which incoming mail may start a task, what the task may do, and what it must never do without approval
- [Apply least privilege to connectors](connector-least-privilege/SKILL.md) - granting each connected account the narrowest scope that enables the named task, read-only first
- [Evaluate an MCP connector](mcp-connector-evaluation/SKILL.md) - vetting a custom MCP server's tools, data access and maintainer before connecting it to an autonomous agent
- [Scope a cloud-browser task](cloud-browser-task-scoping/SKILL.md) - bounding autonomous browsing to named sites, named actions and a stop condition, with downloads treated as untrusted
- [Hand off to Browser Operator](browser-operator-handoff/SKILL.md) - deciding which steps belong in the user's own browser session and which in the cloud sandbox, and what evidence crosses between them
- [Set Manus Studio permission modes](desktop-studio-permissions/SKILL.md) - choosing desktop permission levels per folder and per action type so local files and terminal access stay bounded
- [Orchestrate parallel tasks](parallel-task-orchestration/SKILL.md) - running several Manus tasks at once without duplicated research, conflicting edits or a credit stampede
- [Organise a Manus project workspace](project-workspace-organisation/SKILL.md) - structuring a Project so briefs, inputs, drafts and finals are distinguishable months later
- [Author a reusable Manus Skill](skill-authoring-for-manus/SKILL.md) - capturing a repeated workflow as a Skill with inputs, steps, credit expectations and failure behaviour
- [Log prompt iterations](prompt-iteration-logging/SKILL.md) - recording what changed between runs and what it did to quality and credit cost, so improvements are evidence-based
- [Verify sources independently](source-verification/SKILL.md) - opening the cited source and confirming it says what the deliverable claims, at the cited place
- [Audit citations at scale](citation-auditing/SKILL.md) - sampling citations across a long deliverable to estimate reliability before trusting the whole
- [Check numerical claims](numerical-claim-checking/SKILL.md) - recomputing percentages, growth rates and totals from their stated bases and hunting unit and period mismatches
- [Acceptance-test a deliverable](deliverable-acceptance-testing/SKILL.md) - running the spec's acceptance tests literally, including edge cases the builder did not consider
- [Write a revision request](revision-request-writing/SKILL.md) - asking for changes as a numbered list with locations and desired outcomes, separating must-fix from nice-to-have
- [Track cost per deliverable](cost-per-deliverable-tracking/SKILL.md) - attributing credits to finished artefacts so value judgements use real unit costs
- [Plan task concurrency](concurrency-planning/SKILL.md) - matching parallel task count to plan limits and to your own review capacity, which is usually the real bottleneck
- [Plan failure recovery](failure-recovery-planning/SKILL.md) - deciding in advance what happens when a long run stalls, loops or returns unusable output mid-budget
- [Defend against prompt injection](prompt-injection-defence/SKILL.md) - treating webpages, mail and documents Manus reads as data, and instructing it to flag embedded instructions instead of obeying them
- [Minimise sensitive data](sensitive-data-minimisation/SKILL.md) - redacting, aggregating or sampling data before it enters a cloud sandbox, keeping identifiers out by default
- [Keep a connection register](account-connection-register/SKILL.md) - recording every connected account, scope, date and revocation path so exit is a checklist, not archaeology
- [Plan export and exit](export-and-exit-planning/SKILL.md) - keeping copies of briefs, deliverables and confirmations outside Manus so a shutdown or lockout loses nothing essential
- [Test a vendor capability claim](vendor-claim-testing/SKILL.md) - designing a small, cheap, decisive test of a documented capability before depending on it for real work
- [Refine a research question](research-question-refinement/SKILL.md) - narrowing a broad topic into answerable questions with populations, periods and measures attached
- [Draft an interview guide](interview-guide-drafting/SKILL.md) - building non-leading questions sequenced from broad to specific, with probes and consent wording
- [Delegate survey analysis](survey-analysis-delegation/SKILL.md) - handing over response data with the questionnaire, coding rules for free text and significance cautions
- [Review document conversions](document-conversion-review/SKILL.md) - checking converted documents for lost tables, footnotes, figures and reading-order damage
- [Check PDF extraction](pdf-extraction-checking/SKILL.md) - verifying extracted text and tables against the original PDF, especially multi-column layouts and scanned pages
- [Write an image brief](image-brief-writing/SKILL.md) - specifying subject, composition, style references, dimensions and forbidden elements so generated images are reviewable
- [Brief a video edit](video-edit-briefing/SKILL.md) - giving cut points, captions, pacing and export specs, with rights-cleared assets only
- [Review design assets](design-asset-review/SKILL.md) - judging generated design work against brand rules, accessibility contrast and export requirements
- [Build website content with Manus](website-content-build/SKILL.md) - producing pages from a sitemap and source facts, with claims sourced and calls to action matched to real offers
- [Design a landing-page experiment](landing-page-experiment/SKILL.md) - framing one hypothesis, one changed element and a decision rule before generating variants
- [Audit existing automations](workflow-automation-audit/SKILL.md) - inventorying scheduled and triggered automations, their owners, costs and last useful output
- [Hand off work in a team workspace](team-collaboration-handoff/SKILL.md) - passing a Manus project to a colleague with state, open decisions and credit budget intact
- [Delegate from Slack](slack-task-delegation/SKILL.md) - turning a Slack thread into a bounded Manus task with the decision context attached and results returned to the thread
- [Design a Zapier chain around Manus](zapier-chain-design/SKILL.md) - placing Manus as one step in a Zapier workflow with validation before and after the agent step
- [Brief a GitHub-connected task](github-task-briefing/SKILL.md) - scoping repository work to an issue, a branch and reviewable changes, with no direct pushes to protected branches
- [Capture knowledge into Notion](notion-knowledge-capture/SKILL.md) - turning finished Manus work into durable Notion pages with sources, decisions and dates, not raw transcripts

## Related

- [Manus overview](../README.md)

## Expansion additions (2026-12-25) — 20 new items

- [Pricing page analysis](pricing-page-analysis/SKILL.md) — Analysing competitor pricing pages into a checked comparison.
- [User interview synthesis](user-interview-synthesis/SKILL.md) — Synthesising interview transcripts into themes with quotes checked.
- [Financial model review](financial-model-review/SKILL.md) — Reviewing a spreadsheet model for formula and assumption errors.
- [SEO content audit](seo-content-audit/SKILL.md) — Auditing website content for search and accuracy issues.
- [Accessibility audit of a build](accessibility-audit-build/SKILL.md) — Auditing a built site or app for accessibility defects.
- [Brand asset production](brand-asset-production/SKILL.md) — Producing brand assets from a brief with usage rules.
- [Podcast production support](podcast-production-support/SKILL.md) — Transcribing, summarising and clipping podcast episodes.
- [Ebook production](ebook-production/SKILL.md) — Turning a manuscript into a formatted ebook with checks.
- [Database cleaning delegation](database-cleaning/SKILL.md) — Cleaning a database extract with deduplication rules.
- [Geospatial analysis brief](geospatial-analysis/SKILL.md) — Analysing location data into maps with privacy aggregation.
- [Sentiment analysis review](sentiment-analysis-review/SKILL.md) — Reviewing sentiment analysis for bias and sample issues.
- [Contract summary review](contract-summary-review/SKILL.md) — Summarising contracts with clause-level references.
- [Training material production](training-material-production/SKILL.md) — Producing training materials from expert notes.
- [Image batch production](image-batch-production/SKILL.md) — Producing image batches from briefs with rejection criteria.
- [Voiceover script production](voiceover-script-production/SKILL.md) — Writing voiceover scripts timed to video cuts.
- [App store listing draft](app-store-listing-draft/SKILL.md) — Drafting app store listings from build features and screenshots.
- [Investor deck production](investor-deck-production/SKILL.md) — Producing investor decks from metrics with source discipline.
- [Policy document draft](policy-document-draft/SKILL.md) — Drafting policy documents from requirements and examples.
- [Curriculum design support](curriculum-design-support/SKILL.md) — Designing course curricula from learning objectives.
- [Prototype usability test plan](prototype-usability-test/SKILL.md) — Planning usability tests for a Manus-built prototype.

[Back to Manus overview](../README.md)
