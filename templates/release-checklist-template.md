# Release Checklist — <product> <version>

## Gates (all must pass; never weaken a gate to pass it)
- [ ] Tests run in the release tree: command + result recorded
- [ ] Build artifact produced and hashed (size + SHA-256)
- [ ] Screenshots/video of the actual build reviewed at device size
- [ ] Licences of every bundled asset/dependency recorded with source
- [ ] No secrets, keys, or private data in the artifact or repo
- [ ] Changelog written; known issues listed honestly

## States
- **Passed:**
- **Failed:**
- **Not run:**
- **Not tested:** (real device / store review / production — name them)

## Approvals
- [ ] Owner approval to publish: <name, date>
- [ ] Store/platform requirements checked against current official rules

## Rollback
How to revert if the release breaks, and who can trigger it.
