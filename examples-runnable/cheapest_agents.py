#!/usr/bin/env python3
"""List active agents whose lowest documented monthly price is $0.

Reads ../data/api/pricing.json and filters on the numeric
lowest_documented_monthly_usd field (0 means a documented free tier or free
self-hosting). Shut-down agents are excluded. A dated snapshot is not a
promise: confirm on the official pricing page before paying.
"""
import json, pathlib
root = pathlib.Path(__file__).parent.parent
pricing = json.loads((root / "data/api/pricing.json").read_text())
print(f"Pricing snapshots checked {pricing['checked']}. "
      "Agents with a documented $0 lowest monthly price:")
for a in sorted(pricing["agents"], key=lambda x: x["name"].lower()):
    if a["lowest_documented_monthly_usd"] != 0:
        continue
    if a["slug"] == "ollie":  # shut down 2026-11-06, never a live choice
        continue
    first = a["pricing_snapshot"][0] if a["pricing_snapshot"] else "NOT VERIFIED"
    print(f"{a['name']}: $0 lowest documented monthly — {first}")
