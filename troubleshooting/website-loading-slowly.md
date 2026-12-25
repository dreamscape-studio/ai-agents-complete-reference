# Website Loads Slowly for Visitors — Troubleshooting Guide

[← Troubleshooting index](README.md)


**Area:** Web and business

## Symptoms

- Pages take many seconds, images appear late, visitors abandon, search tools flag performance.

Work through the checks in order: they run from the most common and cheapest causes to the least common. Change one thing at a time and retest, so you know what actually fixed it.

## Safety and scope

Only do checks and fixes within your competence, with power, water or fuel isolated where the steps require it. Stop and get qualified help the moment you meet damage, burning smells, leaks you cannot isolate, or anything the "When to call a specialist" section describes.

## Likely causes, ranked

| Rank | Cause | Typical clue |
|---:|---|---|
| 1 | Oversized images and media | Page weight dominated by multi-megabyte photos or autoplay video |
| 2 | Too many scripts and plugins | Slowdown grew as trackers, chat widgets and plugins accumulated |
| 3 | Slow hosting or database | Server response time high even for simple pages at quiet hours |
| 4 | Uncached pages and no CDN | Visitors far from the server suffer most; repeat views no faster |

## Checks, in order

1. **Oversized images and media:** Run a page-weight or performance test and sort assets by size.
2. **Too many scripts and plugins:** List third-party scripts and disable non-essential ones on a staging copy.
3. **Slow hosting or database:** Measure time to first byte from several locations and times.
4. **Uncached pages and no CDN:** Compare first and repeat load, and test from another region.

## Fixes

1. **If it is oversized images and media:** Resize and compress images to display size, use modern formats, and lazy-load below-the-fold media.
2. **If it is too many scripts and plugins:** Remove or defer scripts, keep plugins updated, and measure after each change.
3. **If it is slow hosting or database:** Enable caching, clean autoloaded data with developer help, or move to hosting matched to traffic.
4. **If it is uncached pages and no CDN:** Configure full-page caching and a content delivery network, then verify logged-in and checkout pages still work.

## Verify the fix

Repeat the exact conditions that produced the symptom: same room, load, settings, time of day or workload. A fix counts only when the symptom stays away through a full normal cycle of use, not just the first minute. If it returns, note which ranked cause you ruled out and move to the next one rather than repeating the same fix.

## When to call a specialist

A web developer or performance specialist for database, server or checkout-path problems, and your host for infrastructure faults. Back up fully before performance changes on a live store.

## Prevention

Set an image-size budget for uploads, review plugins quarterly, and monitor performance monthly rather than after complaints.

## Record

| Date | Symptom seen | Check result | Action taken | Outcome |
|---|---|---|---|---|
|  |  |  |  |  |

Keeping this log turns a recurring fault into evidence a specialist can use, and stops you paying to rediscover the same cause.
