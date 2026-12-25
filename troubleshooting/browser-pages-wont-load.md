# Browser Pages Will Not Load but Apps Work — Troubleshooting Guide

[← Troubleshooting index](README.md)


**Area:** Home technology

## Symptoms

- Messaging and streaming apps work.
- Websites time out or show name-resolution errors.
- One browser may differ from another.

Work through the checks in order: they run from the most common and cheapest causes to the least common. Change one thing at a time and retest, so you know what actually fixed it.

## Safety and scope

Only do checks and fixes within your competence, with power, water or fuel isolated where the steps require it. Stop and get qualified help the moment you meet damage, burning smells, leaks you cannot isolate, or anything the "When to call a specialist" section describes.

## Likely causes, ranked

| Rank | Cause | Typical clue |
|---:|---|---|
| 1 | Browser extension or profile fault | Private/incognito window loads pages normally |
| 2 | DNS problem | Errors mention the server address not being found |
| 3 | VPN or security software | Failures start when a VPN or filter connects |
| 4 | Date, time or certificate issue | Warnings say a certificate is not yet valid or expired |

## Checks, in order

1. **Browser extension or profile fault:** Open the same site in a private window and in a second browser.
2. **DNS problem:** Try a well-known site by name on another device on the same network.
3. **VPN or security software:** Disconnect the VPN briefly and reload one page.
4. **Date, time or certificate issue:** Check the device date, time and time zone are automatic.

## Fixes

1. **If it is browser extension or profile fault:** Disable extensions one at a time, then clear site data for the failing site.
2. **If it is dNS problem:** Restart the router; if your provider allows, test their recommended DNS settings and note the originals first.
3. **If it is vPN or security software:** Update the VPN app, switch its server, or exclude the browser only if you understand the security trade-off.
4. **If it is date, time or certificate issue:** Correct the clock, then reload; never click through certificate warnings on banking or email sites.

## Verify the fix

Repeat the exact conditions that produced the symptom: same room, load, settings, time of day or workload. A fix counts only when the symptom stays away through a full normal cycle of use, not just the first minute. If it returns, note which ranked cause you ruled out and move to the next one rather than repeating the same fix.

## When to call a specialist

Your provider if every device fails name lookups after a router restart. A security professional or your bank's official number if certificate warnings appear on financial sites with a correct clock.

## Prevention

Keep the browser updated, review extensions quarterly, and leave automatic date and time on.

## Record

| Date | Symptom seen | Check result | Action taken | Outcome |
|---|---|---|---|---|
|  |  |  |  |  |

Keeping this log turns a recurring fault into evidence a specialist can use, and stops you paying to rediscover the same cause.
