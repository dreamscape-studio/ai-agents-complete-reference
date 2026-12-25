# Video and content publishing plan

[All videos](README.md) · [Repository home](../README.md)

## What exists now

Twelve produced, captioned slide-cut videos (20 seconds each, 1280x720,
H.264/AAC, silent with burned-in text) in [`mp4/`](mp4/), one per shooting
script in [`scripts/`](scripts/). Each has an English sidecar subtitle file
in [`subtitles/`](subtitles/), a thumbnail in [`thumbnails/`](thumbnails/),
and a machine-readable entry in [`metadata.json`](metadata.json). The
60-90 second screen-recorded versions described by the scripts are a later
production step; these slide cuts are the publishable-now version and must
not be described as screen recordings or voiceovers.

Honesty rules for every post: say "unofficial", keep the dated-snapshot and
NOT VERIFIED wording, never quote a price or count from a video without
rechecking the dated source page, and link the repository, not a mirror.

## Release order (one per day, 12 days)

| Day | Video | Angle for the post text |
|---|---|---|
| 1 | 01 Repo Tour | Launch: what this reference is and is not |
| 2 | 02 Choose Your Agent | Decision help, not rankings hype |
| 3 | 03 Install a Pack | First hands-on step |
| 4 | 04 AgentRef CLI | For terminal users |
| 5 | 05 Compare Pricing | Dated prices, recheck before paying |
| 6 | 06 Skill Quality | Evidence over adjectives |
| 7 | 07 Data API | For builders using the catalog as data |
| 8 | 08 Use-Case Packs | Start from the job |
| 9 | 09 Pairwise Comparisons | Trade-offs, honest ties |
| 10 | 10 Price Alerts | Change watching, official confirmation |
| 11 | 11 Contribute | Call for sourced corrections |
| 12 | 12 Daily Expansion | How growth stays auditable |

## Per-platform use

- **16:9 (as produced):** repository README embed, YouTube, X, LinkedIn,
  Mastodon. Upload the matching `.en.srt` as the caption track; do not rely
  on auto-captions for a silent video.
- **9:16 cut (not yet produced):** TikTok, Shorts, Reels. Re-render rather
  than crop, so burned-in text stays inside the safe area; the build script
  in [`tools/`](tools/) is the starting point. Do not publish a centre-crop
  that cuts off words.
- **Thumbnail:** use the matching file in `thumbnails/`; alt text is the
  video title plus the hook line from `metadata.json`.

## Post template (copy, then fill)

```text
<Hook line from metadata.json>

Episode <n> of 12 from AI Agents - Complete - Reference, an unofficial MIT
reference. Everything shown is dated and sourced; unconfirmed items are
marked NOT VERIFIED.

Repository: <link>
Corrections welcome - cite a dated primary source.
```

## Cadence after the first 12

- One new video only when a repository section materially changes; update
  the script first, rebuild with `tools/build_videos.py`, re-verify with
  ffprobe, and note the change in the post. Never repost an unchanged video
  as new.
- Pricing and comparison videos expire fastest: recheck their source pages
  before every repost, and retire a video whose claims no longer match.
- Keep a simple log of where each episode was posted (platform, date, URL)
  in the release notes of the next repository version; do not invent
  view or engagement numbers.

## Accessibility checklist before posting

- [ ] `.en.srt` uploaded and selected as the caption track
- [ ] Alt text / description contains the hook and the unofficial notice
- [ ] No claim in the post text that the video itself does not make
- [ ] Repository link tested; licence stated as MIT
