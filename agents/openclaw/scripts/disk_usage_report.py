#!/usr/bin/env python3
"""Report disk usage by top-level folder under a directory.

Useful before backups and local-model downloads. Read-only.
"""
import argparse, os, sys

def folder_size(path):
    total = 0
    for dirpath, _dirs, filenames in os.walk(path):
        for name in filenames:
            try:
                total += os.path.getsize(os.path.join(dirpath, name))
            except OSError:
                pass
    return total

def human(n):
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="directory to measure")
    args = ap.parse_args()
    rows = []
    for entry in sorted(os.listdir(args.directory)):
        full = os.path.join(args.directory, entry)
        size = folder_size(full) if os.path.isdir(full) else os.path.getsize(full)
        rows.append((size, entry))
    for size, entry in sorted(rows, reverse=True):
        print(f"{human(size):>10s}  {entry}")
    print(f"{human(sum(s for s, _ in rows)):>10s}  TOTAL")
    return 0

if __name__ == "__main__":
    sys.exit(main())
