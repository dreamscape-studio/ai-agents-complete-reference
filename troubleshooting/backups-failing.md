# Backups Keep Failing — Troubleshooting Guide

[← Troubleshooting index](README.md)


**Area:** Office technology

## Symptoms

- Backup jobs error out, last successful backup is old, restore has never been tested.

Work through the checks in order: they run from the most common and cheapest causes to the least common. Change one thing at a time and retest, so you know what actually fixed it.

## Safety and scope

Only do checks and fixes within your competence, with power, water or fuel isolated where the steps require it. Stop and get qualified help the moment you meet damage, burning smells, leaks you cannot isolate, or anything the "When to call a specialist" section describes.

## Likely causes, ranked

| Rank | Cause | Typical clue |
|---:|---|---|
| 1 | Destination full or disconnected | Errors mention space, missing drive or unreachable network share |
| 2 | Permissions or locked files | Specific files skipped every run, often databases or open documents |
| 3 | Credentials expired | Failure began after a password or token change |
| 4 | Silent failure with no alerts | Nobody noticed weeks of failures until data was needed |

## Checks, in order

1. **Destination full or disconnected:** Check destination free space and that the drive or share is present.
2. **Permissions or locked files:** Read the job log for the exact skipped paths.
3. **Credentials expired:** Check the backup account's sign-in status in the backup console.
4. **Silent failure with no alerts:** Check when the last verified restore happened, not just the last job.

## Fixes

1. **If it is destination full or disconnected:** Free space, reconnect the destination, and set retention so old backups rotate instead of filling the disk.
2. **If it is permissions or locked files:** Use application-aware backup for databases and schedule around open files, with IT help for permissions.
3. **If it is credentials expired:** Update credentials through the provider's secure flow and run a manual job to confirm.
4. **If it is silent failure with no alerts:** Enable failure alerts to a monitored mailbox and test restores on a schedule.

## Verify the fix

Repeat the exact conditions that produced the symptom: same room, load, settings, time of day or workload. A fix counts only when the symptom stays away through a full normal cycle of use, not just the first minute. If it returns, note which ranked cause you ruled out and move to the next one rather than repeating the same fix.

## When to call a specialist

IT support or a data-recovery firm if the only copy of important data is on a failing drive. Stop writing to a drive making clicking noises and seek specialist help.

## Prevention

Follow a 3-2-1 pattern where practical: three copies, two media, one off-site, with restores tested quarterly.

## Record

| Date | Symptom seen | Check result | Action taken | Outcome |
|---|---|---|---|---|
|  |  |  |  |  |

Keeping this log turns a recurring fault into evidence a specialist can use, and stops you paying to rediscover the same cause.
