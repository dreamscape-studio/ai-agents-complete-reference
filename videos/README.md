# Explainer videos

[Repository home](../README.md) · [Content plan](CONTENT-PLAN.md) ·
[Production notes](PRODUCTION.md) · [Metadata](metadata.json)

Twelve produced videos, one per shooting script: 20-second captioned slide
cuts (1280x720 MP4, silent, burned-in English text) in [`mp4/`](mp4/), with
English subtitles in [`subtitles/`](subtitles/) and thumbnails in
[`thumbnails/`](thumbnails/). The 60-90 second screen-recorded versions
described by the scripts, and 9:16 cuts, are not produced yet; see
[PRODUCTION.md](PRODUCTION.md) for measured ffprobe results and
[CONTENT-PLAN.md](CONTENT-PLAN.md) for the publishing plan.

| # | Video | Script | Subtitles |
|---|---|---|---|
| 1 | [Repo Tour](mp4/01-repo-tour.mp4) | [script](scripts/01-repo-tour.md) | [srt](subtitles/01-repo-tour.en.srt) |
| 2 | [Choose Your Agent](mp4/02-choose-your-agent.mp4) | [script](scripts/02-choose-your-agent.md) | [srt](subtitles/02-choose-your-agent.en.srt) |
| 3 | [Install a Pack](mp4/03-install-a-pack.mp4) | [script](scripts/03-install-a-pack.md) | [srt](subtitles/03-install-a-pack.en.srt) |
| 4 | [AgentRef CLI](mp4/04-agentref-cli.mp4) | [script](scripts/04-agentref-cli.md) | [srt](subtitles/04-agentref-cli.en.srt) |
| 5 | [Compare Pricing](mp4/05-compare-pricing.mp4) | [script](scripts/05-compare-pricing.md) | [srt](subtitles/05-compare-pricing.en.srt) |
| 6 | [Skill Quality](mp4/06-skill-quality.mp4) | [script](scripts/06-skill-quality.md) | [srt](subtitles/06-skill-quality.en.srt) |
| 7 | [Data API](mp4/07-data-api.mp4) | [script](scripts/07-data-api.md) | [srt](subtitles/07-data-api.en.srt) |
| 8 | [Use-Case Packs](mp4/08-use-case-packs.mp4) | [script](scripts/08-use-case-packs.md) | [srt](subtitles/08-use-case-packs.en.srt) |
| 9 | [Pairwise Comparisons](mp4/09-pairwise-comparisons.mp4) | [script](scripts/09-pairwise-comparisons.md) | [srt](subtitles/09-pairwise-comparisons.en.srt) |
| 10 | [Price Alerts](mp4/10-price-alerts.mp4) | [script](scripts/10-price-alerts.md) | [srt](subtitles/10-price-alerts.en.srt) |
| 11 | [Contribute](mp4/11-contribute.mp4) | [script](scripts/11-contribute.md) | [srt](subtitles/11-contribute.en.srt) |
| 12 | [Daily Expansion](mp4/12-daily-expansion.mp4) | [script](scripts/12-daily-expansion.md) | [srt](subtitles/12-daily-expansion.en.srt) |

Rebuild everything with `python3 videos/tools/build_videos.py` (ffmpeg, ffprobe,
Pillow). Unofficial reference; MIT licence; corrections welcome.
