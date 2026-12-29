# Mobile development skills

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Mobile development skills focus on what makes apps different from websites: small screens, interrupted sessions, permissions, offline states, store review, and a wide device matrix. They help specify states and edge cases early and run disciplined release checklists.

## What you can ask

- "Turn this screen spec into states: loading, empty, error, offline, success, with acceptance tests."
- "Build a release checklist: version, signing, permissions audit, store copy, rollback."
- "Triage this crash log: ranked causes, evidence to confirm each, fix order."
- "Review these permission requests against features; which can be deferred or removed?"
- "Draft store listing copy and screenshot captions from these features."
- "Plan testing across screen sizes and OS versions with the smallest matrix that covers risk."

## How it works

- Specify state and transitions before visual polish.
- Test on the smallest supported screen and oldest supported OS first.
- Label emulator results and real-device results separately, always.

## Limits and approvals

- Store policies change; verify current rules in official documentation before submitting.
- Signing keys and store accounts are owner-only assets; never paste them into prompts.
- Performance on your phone does not prove performance on low-end devices.

## Tips

- Keep a permissions justification table; reviewers and users both ask.
- Screenshot every screen at phone width for design review.
- Write the rollback plan before release day, not during an incident.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
