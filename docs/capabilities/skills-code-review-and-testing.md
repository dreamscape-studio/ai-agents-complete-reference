# Code review and testing skills

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Code review and testing skills are the quality gate: reading diffs for correctness and security, writing tests that fail on real bugs, and reporting evidence honestly. A test that has never failed on a planted bug proves little; these skills treat that scepticism as a feature.

## What you can ask

- "Review this pull request: correctness first, then security, then tests, then style."
- "Write tests for this module and show one failing on the current buggy version."
- "Which behaviours of this function are untested? Rank by risk, not by line coverage."
- "Refactor this function for readability without behaviour change; prove tests still pass."
- "Audit this test suite for flaky patterns: time, randomness, network, shared state."
- "Prepare a release gate checklist with evidence required per item."

## How it works

- Reviewer should not be the executor where possible; fresh eyes catch assumed context.
- Tests should assert behaviour and edge cases, not mirror the implementation.
- Report passed, failed, and not-run as three separate lists.

## Limits and approvals

- High coverage can hide weak assertions; read what tests actually check.
- Security review by an agent supplements, and never replaces, qualified review for sensitive systems.
- Flaky tests ignored become real failures ignored; fix or quarantine with an owner.

## Tips

- Plant a bug occasionally to prove the suite can fail.
- Keep review comments specific: line, problem, suggested fix, severity.
- Record gate results with the release so future debugging has facts.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
