#!/usr/bin/env python3
"""Check the age of the newest file in a backup directory.

Exits non-zero when the newest backup is older than your threshold, so a
schedule can alert instead of failing silently. Read-only.
"""
import argparse, os, sys, time

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="backup directory")
    ap.add_argument("--max-age-hours", type=float, default=48, help="alert threshold")
    args = ap.parse_args()
    newest = None
    for dirpath, _dirs, filenames in os.walk(args.directory):
        for name in filenames:
            full = os.path.join(dirpath, name)
            mtime = os.path.getmtime(full)
            if newest is None or mtime > newest[0]:
                newest = (mtime, os.path.relpath(full, args.directory))
    if newest is None:
        print("No backup files found.")
        return 1
    age_hours = (time.time() - newest[0]) / 3600
    print(f"Newest backup: {newest[1]} ({age_hours:.1f} hours old)")
    if age_hours > args.max_age_hours:
        print(f"STALE: older than {args.max_age_hours} hours.")
        return 1
    print("Fresh enough.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
