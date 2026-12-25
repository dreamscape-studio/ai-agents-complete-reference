#!/usr/bin/env python3
"""Find duplicate files by content hash under a directory.

Duplicated memory notes drift apart; this finds exact copies. Read-only.
"""
import argparse, collections, hashlib, os, sys

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="directory to scan")
    ap.add_argument("--min-size", type=int, default=1, help="ignore files smaller than this")
    args = ap.parse_args()
    by_hash = collections.defaultdict(list)
    for dirpath, _dirs, filenames in os.walk(args.directory):
        for name in filenames:
            full = os.path.join(dirpath, name)
            if os.path.getsize(full) >= args.min_size:
                by_hash[digest(full)].append(os.path.relpath(full, args.directory))
    groups = [paths for paths in by_hash.values() if len(paths) > 1]
    for paths in sorted(groups):
        print("Duplicate group:")
        for path in sorted(paths):
            print(f"  {path}")
    print(f"{len(groups)} duplicate group(s).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
