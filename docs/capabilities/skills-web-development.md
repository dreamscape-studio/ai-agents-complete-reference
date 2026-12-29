# Web development skills

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Web development skills cover the full loop of building sites and web apps: planning slices, writing and reviewing code, testing, accessibility, performance, and documentation. Used well, they enforce the boring disciplines (tests, small diffs, evidence) that keep a codebase healthy.

## What you can ask

- "Plan this feature: riskiest unknown, smallest working slice, then ordered follow-ups."
- "Review this diff for bugs, security issues, and missing tests, quoting exact lines."
- "Write tests for this form validation, including empty, malformed, and boundary inputs."
- "Audit this page for accessibility: headings, labels, contrast, focus order, alt text."
- "Explain this codebase's routing and data flow, and where a new page belongs."
- "Draft API docs from these handlers with request and response examples."

## How it works

- Define 'works' testably before coding; acceptance checks first, implementation second.
- Keep diffs small enough to review; split by behaviour, not by file count.
- Run tests and report passed, failed, and not-run separately.

## Limits and approvals

- Generated code can contain security flaws; review auth, payments, and data handling personally.
- Browser and device behaviour needs real testing; a code read is not a render check.
- Check licences of generated snippets and suggested libraries before shipping.

## Tips

- Ask for the test evidence, not just a summary of changes.
- Record project conventions in the repo so every session inherits them.
- Screenshot key screens at phone width before calling UI done.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
