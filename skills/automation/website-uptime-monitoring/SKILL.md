---
name: website-uptime-monitoring
description: "Use when monitoring sites for downtime, slow responses, and certificate expiry."
license: MIT
---

# Website Uptime Monitoring

## When to use

Outages are discovered by customers instead of the team.

## Inputs

- Sites and critical pages
- Check interval
- Alert recipients
- Escalation path

## Steps

1. Monitor home page plus one critical flow page
2. Check from multiple regions to avoid false alarms
3. Alert on consecutive failures, not single blips
4. Track response time trends, not only up or down
5. Add certificate and domain expiry alerts well ahead

## Output

Uptime monitoring with escalation and expiry alerts.

## Quality checks

- False alarms are rare and explained
- Certificate expiry warned weeks ahead
- Alerts reach a human who can act

## Limits

- Monitoring detects problems
- It does not fix root causes
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
