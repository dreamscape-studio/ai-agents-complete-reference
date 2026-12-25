# Newsletter Opens and Deliverability Dropped — Troubleshooting Guide

[← Troubleshooting index](README.md)


**Area:** Web and business

## Symptoms

- Opens fall sharply, spam complaints rise, or mail lands in junk after a list or platform change.

Work through the checks in order: they run from the most common and cheapest causes to the least common. Change one thing at a time and retest, so you know what actually fixed it.

## Safety and scope

Only do checks and fixes within your competence, with power, water or fuel isolated where the steps require it. Stop and get qualified help the moment you meet damage, burning smells, leaks you cannot isolate, or anything the "When to call a specialist" section describes.

## Likely causes, ranked

| Rank | Cause | Typical clue |
|---:|---|---|
| 1 | Authentication broken | Drop followed a domain, platform or DNS change |
| 2 | List quality and consent | Old, purchased or scraped addresses bounce and complain |
| 3 | Content and link problems | Spam-folder placement with image-only mail or shortened links |
| 4 | Engagement-based filtering | Gradual decline as unengaged subscribers accumulate |

## Checks, in order

1. **Authentication broken:** Check SPF, DKIM and DMARC alignment in your sending platform's diagnostics.
2. **List quality and consent:** Review bounce and complaint rates by signup source.
3. **Content and link problems:** Send tests to seed inboxes and inspect the spam report your platform gives.
4. **Engagement-based filtering:** Segment opens over recent campaigns.

## Fixes

1. **If it is authentication broken:** Fix records exactly as the platform specifies and allow DNS propagation before judging.
2. **If it is list quality and consent:** Remove hard bounces and unengaged addresses, never buy lists, and use confirmed opt-in.
3. **If it is content and link problems:** Balance text and images, use your own domain links, and write subject lines that match content.
4. **If it is engagement-based filtering:** Send less often to the unengaged, run a re-permission campaign, then sunset non-responders.

## Verify the fix

Repeat the exact conditions that produced the symptom: same room, load, settings, time of day or workload. A fix counts only when the symptom stays away through a full normal cycle of use, not just the first minute. If it returns, note which ranked cause you ruled out and move to the next one rather than repeating the same fix.

## When to call a specialist

Your email platform's deliverability team for blocklistings or domain reputation damage. Do not rotate domains to evade filters; fix consent and authentication instead.

## Prevention

Authenticate every sending domain, clean lists continuously, and monitor bounces and complaints after each send.

## Record

| Date | Symptom seen | Check result | Action taken | Outcome |
|---|---|---|---|---|
|  |  |  |  |  |

Keeping this log turns a recurring fault into evidence a specialist can use, and stops you paying to rediscover the same cause.
