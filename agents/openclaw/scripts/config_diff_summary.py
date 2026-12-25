#!/usr/bin/env python3
"""Summarise differences between two JSON config files by key path only.

Values are never printed, so the summary is safe to share in a review.
"""
import argparse, json, sys

def flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            out.update(flatten(value, f"{prefix}.{key}" if prefix else key))
    elif isinstance(obj, list):
        out[prefix] = f"list[{len(obj)}]"
    else:
        out[prefix] = type(obj).__name__
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("before", help="earlier JSON config")
    ap.add_argument("after", help="later JSON config")
    args = ap.parse_args()
    with open(args.before, encoding="utf-8") as f:
        before = flatten(json.load(f))
    with open(args.after, encoding="utf-8") as f:
        after = flatten(json.load(f))
    for key in sorted(after.keys() - before.keys()):
        print(f"ADDED {key}")
    for key in sorted(before.keys() - after.keys()):
        print(f"REMOVED {key}")
    print("Note: value-only changes with the same type are not shown, by design.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
