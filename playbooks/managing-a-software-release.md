# Managing a Software Release Playbook

[← Playbooks index](README.md)

## Goal

Ship a version with known contents, tested paths, and a rollback you have actually practised.

## Prerequisites

- A frozen scope and a changelog draft
- A staging environment resembling production
- Named roles for release lead, tester, and communications

## Phases

### Phase 1: Freeze and verify

1. Cut the release branch and allow only fixes for release-blocking defects.
2. Run automated tests plus manual checks of the five critical user journeys.

### Phase 2: Prepare the landing

1. Write release notes in user language and brief support on changes.
2. Back up data and rehearse the rollback on staging, timing it.

### Phase 3: Release in a quiet window

1. Deploy early in a working day with the team present, never Friday evening.
2. Monitor errors, performance, and support contacts for the first hours.

### Phase 4: Close the loop

1. Announce completion, archive artefacts, and hold a short retrospective.
2. File follow-up defects with owners instead of letting them evaporate.

## Checkpoints

- [ ] Rollback rehearsed and timed before release
- [ ] Critical journeys verified on staging and after deploy
- [ ] Support briefed before users see changes

## Common errors

- Releasing untested 'small' changes bundled silently
- No rollback because 'it will probably be fine'
- Deploying when nobody is around to watch
