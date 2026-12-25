#!/usr/bin/env python3
"""Detect documented pricing changes against the recorded history.

Compares data/agents.json pricing snapshots with the latest snapshot in
data/price-history.json. Read-only by default; --record appends today's
snapshot and an RSS item only when something actually changed.

Usage: python3 tools/price_watch.py [--record] [--date YYYY-MM-DD]
"""
import argparse, datetime, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", action="store_true")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    args = ap.parse_args()
    agents = json.load(open(ROOT / "data/agents.json"))["agents"]
    hist_path = ROOT / "data/price-history.json"
    hist = json.load(open(hist_path))
    latest = hist["snapshots"][-1]["agents"] if hist["snapshots"] else {}
    changes = []
    for a in agents:
        if latest.get(a["slug"]) != a["pricing_snapshot"]:
            changes.append(a["slug"])
    if not changes:
        print(f"no documented pricing changes vs {hist['snapshots'][-1]['date']}")
        return 0
    print("changed:", ", ".join(changes))
    if args.record:
        hist["snapshots"].append({"date": args.date,
            "agents": {a["slug"]: a["pricing_snapshot"] for a in agents}})
        hist_path.write_text(json.dumps(hist, indent=1))
        feed = ROOT / "data/price-changes.xml"
        xml = feed.read_text()
        item = (f"<item><title>Pricing snapshot changed {args.date}: {', '.join(changes)}</title>"
                f"<link>https://github.com/dreamscape-studio/ai-agents-complete-reference/blob/main/data/price-history.json</link>"
                f"<guid>price-{args.date}-{len(hist['snapshots'])}</guid>"
                f"<description>Documented snapshot changed; confirm on official sites. NOT VERIFIED where unconfirmed.</description></item>")
        feed.write_text(xml.replace("</channel>", item + "</channel>"))
        print("recorded snapshot and RSS item")
    return 0

if __name__ == "__main__":
    sys.exit(main())
