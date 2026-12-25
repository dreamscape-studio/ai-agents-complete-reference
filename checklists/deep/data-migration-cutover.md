# Data Migration Cutover Checklist

**When to use:** In the final week before moving production data to a new system.

**Professional boundary:** Data owners approve scope and sign-off; this checklist does not replace database, security or regulatory review.

## Scope and freeze

- [ ] Confirm source and target record counts by table
- [ ] Freeze schema changes and log every exception
- [ ] List records excluded from migration with reasons
- [ ] Agree the cutover window and who can abort it

## Rehearsal

- [ ] Run a full rehearsal on production-like data
- [ ] Time each step and record the slowest stage
- [ ] Test rollback to the pre-migration snapshot
- [ ] Verify migrated totals against source control totals

## Cutover day

- [ ] Take and verify a final backup before starting
- [ ] Pause writes or enable the agreed read-only mode
- [ ] Run migration scripts in the documented order
- [ ] Check row counts, checksums and sample records

## Aftercare

- [ ] Monitor error logs and user reports for 48 hours
- [ ] Keep the old system read-only until sign-off
- [ ] Record defects found and their owners
- [ ] Diary deletion or archiving of the old data

## Common pitfalls

- Migrating without a rehearsed rollback
- Discovering encoding or timezone corruption after go-live
- Deleting the source before users confirm the target

## Sign-off

Completed by: ____________________  Date: ____________________  Next review: ____________________
