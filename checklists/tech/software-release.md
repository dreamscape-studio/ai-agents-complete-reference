# Software Release Checklist

**When to use:** Before releasing a version to users.

## Code readiness

- [ ] Confirm the release branch contains only intended changes
- [ ] Run the full test suite and record pass, fail and skipped counts
- [ ] Review database migrations for reversibility and locking
- [ ] Remove debug flags, test accounts and verbose logging

## Deployment

- [ ] Back up data and verify the backup restores
- [ ] Write the rollback steps and who can call them
- [ ] Deploy to staging with production-like data first
- [ ] Prepare feature flags for risky changes

## Communication

- [ ] Publish release notes in user language, not commit messages
- [ ] Brief support on known issues and workarounds
- [ ] Monitor errors, latency and key funnels after release
- [ ] Diary a review of incidents within one week

## Common pitfalls

- Releasing on Friday evening with no rollback owner
- Migrations that lock tables during peak traffic
- Release notes nobody outside engineering can understand

## Sign-off

Completed by: ____________________  Date: ____________________  Next review: ____________________
