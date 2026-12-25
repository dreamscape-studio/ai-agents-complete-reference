# Database Backup Test Checklist

**When to use:** Monthly, or before any major migration.

## Backup integrity

- [ ] Confirm the latest backup completed and its size is plausible
- [ ] Check encryption and access controls on backup storage
- [ ] Verify retention covers the period your recovery plan promises
- [ ] Record backup location, format and restore tooling version

## Restore rehearsal

- [ ] Restore to an isolated environment, never over production
- [ ] Time the restore and compare with your recovery objective
- [ ] Run row counts and spot checks on critical tables
- [ ] Test that application logins and permissions work on the restored copy

## Record and improve

- [ ] Log who tested, when and what failed
- [ ] Fix gaps and retest the failed step
- [ ] Update the runbook with anything learned
- [ ] Report recovery time honestly to stakeholders

## Common pitfalls

- Backups that have never been restored
- Restoring over production to 'test'
- Retention shorter than the time fraud or corruption takes to notice

## Sign-off

Completed by: ____________________  Date: ____________________  Next review: ____________________
