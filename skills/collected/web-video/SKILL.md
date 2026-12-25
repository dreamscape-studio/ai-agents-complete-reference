---
name: web-video
description: "Encode video for the web in the formats browsers play best, smallest first, with a poster image."
license: MIT
---

# Web Video

- Source: evilmartians/agent-skills (skills/web-video)
- Author: Evil Martians
- Licence: MIT
- Source URL: https://github.com/evilmartians/agent-skills/blob/HEAD/skills/web-video/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Optimizing/compressing/converting a video, screencast, GIF, or animated cover for a website, blog, docs, or landing page, including transparent video. Not editing beyond speed/size, adaptive streaming, or hosted video.

## Inputs

Source video file, target placement (hero, background, inline), transparency need, and size/quality constraints.

## Steps

1. Prefer a proven encoder script/workflow over hand-written ffmpeg flags; read its help before the first encode and map the user's words onto its options (speed, output directory, formats).
2. For ordinary video produce AV1 and H.264 MP4s plus a JPEG poster; add HEVC only on request, since every Safari plays H.264 and only older Apple hardware lacks AV1 decoding.
3. For transparent video produce VP9 WebM plus HEVC with alpha (Safari cannot show VP9 alpha) and a PNG poster.
4. Suggest options the request implies (speed change, downscale, poster) and say why.
5. Report resulting file sizes and dimensions measured from the outputs, and provide the <video> markup with poster and sources smallest-first.

## Outputs

Web-ready video files, a poster, embed markup, and measured sizes.

## Limits and pitfalls

Do not claim a size saving that was not measured. Transparent and autoplay behaviour still needs a real-browser check.
