# Price-change alerts

[Repository home](../README.md) · [Data API](data-api.md)

Documented pricing is a dated snapshot, never a promise. This repository
tracks changes honestly:

- Baseline and every later snapshot: [data/price-history.json](../data/price-history.json)
- RSS feed to subscribe to: [data/price-changes.xml](../data/price-changes.xml)
- Detector: `python3 tools/price_watch.py` compares the current snapshot
  with the recorded history; `--record` appends a snapshot and an RSS item
  only when a documented price actually changed.
- A weekly GitHub Actions workflow runs the detector and opens an issue
  when a change is detected, so a human verifies it against the official
  site before anything is recorded.

Anything unconfirmed stays marked NOT VERIFIED. Confirm pricing on the
official site before paying.
