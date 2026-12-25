# Disaster Recovery Exercise Checklist

**When to use:** At least yearly, and after major infrastructure change.

**Professional boundary:** Exercise only in an isolated environment; never test recovery by harming live systems or real customer data.

## Scenario

- [ ] Pick one realistic failure, not every failure at once
- [ ] State what success looks like in measurable terms
- [ ] Name the exercise lead, scribe and decision-maker
- [ ] Warn affected teams of the exercise window

## Preparation

- [ ] Confirm backups exist for every in-scope system
- [ ] Check restore credentials work before the day
- [ ] Prepare a clean target environment
- [ ] Print contact lists in case normal tools are down

## Exercise

- [ ] Start the clock when the scenario is announced
- [ ] Restore in dependency order, logging each step
- [ ] Verify data integrity, not just that services start
- [ ] Record every missing credential, licence or document

## Review

- [ ] Compare actual recovery time with the target
- [ ] Assign each gap an owner and a date
- [ ] Update runbooks the same week
- [ ] Schedule the next exercise before closing this one

## Common pitfalls

- Treating a backup job success message as proof of restore
- Exercising only the easy systems
- Writing findings nobody owns

## Sign-off

Completed by: ____________________  Date: ____________________  Next review: ____________________
