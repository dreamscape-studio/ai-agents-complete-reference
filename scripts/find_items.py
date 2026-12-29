#!/usr/bin/env python3
"""Search the AI Agents - Complete - Reference catalog from the terminal.

Usage:
  python3 scripts/find_items.py invoice
  python3 scripts/find_items.py --type skills python backup
  python3 scripts/find_items.py --type bundles wedding
  python3 scripts/find_items.py --limit 5 tax

Reads catalog.json in the repository root (offline, read-only) and prints
matching items with safe copy commands. It never downloads, deletes, or
modifies anything; you review and copy files yourself.

Source: original
Licence: MIT
"""
import argparse
import json
import pathlib
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("words", nargs="*", help="search words (all must match)")
    parser.add_argument("--type", default="", help="filter by type, e.g. skills, bundles, scripts")
    parser.add_argument("--limit", type=int, default=20, help="maximum results (default 20)")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    args.type = args.type.lower()
    root = pathlib.Path(__file__).resolve().parent.parent
    catalog_path = root / "catalog.json"
    if not catalog_path.exists():
        print("catalog.json not found; run from a full checkout of the repository.")
        return 1
    items = json.loads(catalog_path.read_text())["items"]
    words = [w.lower() for w in args.words]
    hits = [
        i for i in items
        if (not args.type or i["type"] == args.type)
        and all(w in (i["title"] + " " + i["category"] + " " + i["description"] + " " + i["path"]).lower() for w in words)
    ]
    if args.type and not any(i["type"] == args.type for i in items):
        print("Unknown --type. Valid types: " + ", ".join(sorted({i["type"] for i in items})))
        return 2
    print(f"{len(hits)} result(s)" + (f" for: {' '.join(args.words)}" if words else ""))
    for item in hits[: args.limit]:
        print(f"\n[{item['type']}/{item['category']}] {item['title']}")
        if item["description"]:
            desc = item["description"]
            print(f"  {desc if len(desc) <= 140 else desc[:140].rsplit(chr(32), 1)[0] + chr(8230)}")
        print(f"  path: {item['path']}")
        print(f"  copy: cp --parents {item['path']} .   # review the file first; --parents avoids same-name overwrites")
    if len(hits) > args.limit:
        print(f"\n... and {len(hits) - args.limit} more. Add words or --type to narrow down.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
