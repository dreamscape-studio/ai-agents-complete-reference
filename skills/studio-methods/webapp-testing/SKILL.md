---
license: Apache-2.0
name: webapp-testing
description: "Test a web interface the way a human uses it: real flows in a browser, screenshots at each step, and console and network error checks."
---

# Web App Testing

Original wording of an idea adopted from anthropics/skills (webapp-testing) (Apache-2.0): https://github.com/anthropics/skills
No third-party text copied; attribution kept per licence.

## When to use
Test a web interface the way a human uses it: real flows in a browser, screenshots at each step, and console and network error checks.

## Steps
1. Write critical flows first: sign in, create, edit, delete, sign out.
2. Run them in a real browser at phone and desktop sizes.
3. Screenshot every important state and read console and network errors.
4. Try invalid, empty, and long inputs, plus network loss.
5. Turn every defect into an automated regression test.

## Output
A report of tested flows with screenshots, defects, and regression tests.

## Limits
- Staging or local only; never real user data.
- Source and licence: anthropics/skills (webapp-testing) — Apache-2.0 — https://github.com/anthropics/skills (idea adopted, wording original).
