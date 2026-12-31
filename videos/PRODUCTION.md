# Production notes and measured verification

[All videos](README.md) · [Content plan](CONTENT-PLAN.md) ·
[Repository home](../README.md)

## How these videos were made

Built locally with [`tools/build_videos.py`](tools/build_videos.py)
(Pillow slide rendering + ffmpeg zoom/fade animation + silent AAC track).
All wording and artwork are original to this repository; no screen
recording, stock media, music, or voiceover is included. Each video is a
20-second captioned slide cut (5 slides x 4 seconds) derived from its
60-90 second shooting script in [`scripts/`](scripts/); the longer
screen-recorded versions and a 9:16 re-render are not produced yet.

Format: MP4, H.264 video 1280x720 at 24fps, AAC silent audio, burned-in
English text, sidecar English `.srt` in [`subtitles/`](subtitles/),
thumbnail in [`thumbnails/`](thumbnails/), metadata in
[`metadata.json`](metadata.json); title and description are embedded in
each MP4 (stream language is not set).

Rebuild: `python3 videos/tools/build_videos.py` (needs ffmpeg, ffprobe, Pillow).
Rebuilding overwrites `mp4/`, `subtitles/`, `thumbnails/`, and
`metadata.json` deterministically from the wording in the script.

## Measured results (ffprobe, this build)

| File | Duration | Dimensions | Codec | Size (bytes) |
|---|---|---|---|---|
| mp4/01-repo-tour.mp4 | 20.000s | 1280x720 | h264 | 1,152,368 |
| mp4/02-choose-your-agent.mp4 | 20.000s | 1280x720 | h264 | 1,103,975 |
| mp4/03-install-a-pack.mp4 | 20.000s | 1280x720 | h264 | 1,088,884 |
| mp4/04-agentref-cli.mp4 | 20.000s | 1280x720 | h264 | 1,115,501 |
| mp4/05-compare-pricing.mp4 | 20.000s | 1280x720 | h264 | 1,052,907 |
| mp4/06-skill-quality.mp4 | 20.000s | 1280x720 | h264 | 1,074,835 |
| mp4/07-data-api.mp4 | 20.000s | 1280x720 | h264 | 1,126,273 |
| mp4/08-use-case-packs.mp4 | 20.000s | 1280x720 | h264 | 1,056,195 |
| mp4/09-pairwise-comparisons.mp4 | 20.000s | 1280x720 | h264 | 1,069,383 |
| mp4/10-price-alerts.mp4 | 20.000s | 1280x720 | h264 | 1,045,951 |
| mp4/11-contribute.mp4 | 20.000s | 1280x720 | h264 | 1,074,684 |
| mp4/12-daily-expansion.mp4 | 20.000s | 1280x720 | h264 | 1,062,880 |

All 12 of 12 scripts produced. A frame extracted at 10s from
`04-agentref-cli.mp4` and the `01-repo-tour` thumbnail were visually
checked: text is legible, inside frame, footer and progress dots visible.
Playback on a phone or a publishing platform was NOT TESTED.
