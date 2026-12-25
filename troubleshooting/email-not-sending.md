# Email Will Not Send — Troubleshooting Guide

[← Troubleshooting index](README.md)


**Area:** Home technology

## Symptoms

- Messages sit in the outbox.
- Recipients report nothing arriving.
- Errors mention authentication or server refusal.

Work through the checks in order: they run from the most common and cheapest causes to the least common. Change one thing at a time and retest, so you know what actually fixed it.

## Safety and scope

Only do checks and fixes within your competence, with power, water or fuel isolated where the steps require it. Stop and get qualified help the moment you meet damage, burning smells, leaks you cannot isolate, or anything the "When to call a specialist" section describes.

## Likely causes, ranked

| Rank | Cause | Typical clue |
|---:|---|---|
| 1 | Wrong server or port settings | Failure began after a password or provider change |
| 2 | Authentication or app password | Error says sign-in failed despite a correct password |
| 3 | Attachment too large | Only messages with big files fail |
| 4 | Recipient or domain rejection | One address bounces while others succeed |

## Checks, in order

1. **Wrong server or port settings:** Compare outgoing server settings with your provider's published values.
2. **Authentication or app password:** Sign in to webmail to confirm the account itself works.
3. **Attachment too large:** Send a plain one-line test message.
4. **Recipient or domain rejection:** Read the bounce message in full; it usually names the reason.

## Fixes

1. **If it is wrong server or port settings:** Correct the settings exactly as published, including encryption type, and send a test to yourself.
2. **If it is authentication or app password:** Create an app-specific password if your provider requires one, and update every device.
3. **If it is attachment too large:** Share large files by a link from cloud storage and keep attachments within the provider's stated limit.
4. **If it is recipient or domain rejection:** Correct the address, ask the recipient to allowlist you, and check your domain's SPF/DKIM records if you send from your own domain.

## Verify the fix

Repeat the exact conditions that produced the symptom: same room, load, settings, time of day or workload. A fix counts only when the symptom stays away through a full normal cycle of use, not just the first minute. If it returns, note which ranked cause you ruled out and move to the next one rather than repeating the same fix.

## When to call a specialist

Your email provider if webmail also fails or the account is locked. A deliverability specialist if business mail from your own domain is rejected widely; do not keep resending identical bulk mail.

## Prevention

Keep recovery options current, review connected apps after password changes, and test sending after any settings change.

## Record

| Date | Symptom seen | Check result | Action taken | Outcome |
|---|---|---|---|---|
|  |  |  |  |  |

Keeping this log turns a recurring fault into evidence a specialist can use, and stops you paying to rediscover the same cause.
