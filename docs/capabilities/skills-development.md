# Development skills

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Development skills are reusable playbooks for building software well: planning, coding, code review, testing, debugging, release checks, and documentation. A skill does not add magic; it adds a disciplined method, so the same quality bar is applied every time instead of depending on how the request was phrased.

## What you can ask

- "Review this pull request for bugs, security issues, and missing tests, in that order."
- "Plan this feature: risks first, smallest working slice, then the rest in order."
- "Write tests for this module, including the edge cases most likely to break."
- "Debug this crash: reproduce it, find the root cause, fix it, and prove the fix."
- "Prepare a release checklist and verify each item with evidence, not assumptions."
- "Explain this unfamiliar codebase: architecture, entry points, and where to make my change."
- "Refactor this function for readability without changing behaviour, and show the tests still pass."

## How it works

- Invoke the skill by describing the job; Muse loads the playbook and follows its steps, checklists, and quality gates.
- Good development skills define 'done' testably before building, and separate passed, failed, and not-run checks in the report.
- You can adapt or write your own skills to encode your team's conventions.

## Limits and approvals

- A skill cannot make untested code safe; real devices, real data, and production environments still need their own verification.
- Generated code can contain security flaws and licence problems; review before shipping, especially authentication, payments, and data handling.
- Skills that run commands should be read before use; a playbook from the internet is code-adjacent and deserves the same suspicion.

## Tips

- Ask for the test evidence, not just the summary: commands run and results seen.
- Keep skills small and specific; one skill per job beats a giant general one.
- Record project conventions in the repo so every future session inherits them.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
