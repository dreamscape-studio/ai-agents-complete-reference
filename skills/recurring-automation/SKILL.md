---
name: recurring-automation
description: Design a scheduled check, reminder, or watch that reports only real change and never spams. Use for monitoring, reminders, and periodic reports.
license: MIT
---

# Recurring Automation

## When to use
Watching a platform, price, inbox, or status; daily/weekly reports; deadline reminders.

## Steps
1. Define the source, the check interval, and exactly what counts as "new".
2. Keep state between runs (last seen values) and compare; report only genuine change.
3. Write the silence rule into the task: no routine no-news message unless the user asked for one.
4. Set quiet hours and timezone explicitly in the instructions.
5. Make the job read-only unless action was explicitly authorized; reminders never perform the reminded action.
6. Test one run manually and verify the report format before trusting the schedule.
7. Review periodically: is it still needed, still accurate, still wanted?

## Outputs
A scheduled job with written instructions, state file, and a verified first run.

## Limits
Polling is not live watching: a change that appears and reverts between checks can be missed, and timing is approximate. Say so when it matters.

## Example
Hourly course-platform watch → state compared each run, alert only on a new quiz or approaching deadline, silent otherwise.
