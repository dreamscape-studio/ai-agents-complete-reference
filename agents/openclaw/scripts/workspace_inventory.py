#!/usr/bin/env python3
"""Inventory a workspace: file counts and sizes by extension, largest files.

Helps decide backup scope. Read-only.
"""
import argparse, collections, os, sys

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="workspace directory")
    ap.add_argument("--largest", type=int, default=10, help="largest files to list")
    args = ap.parse_args()
    by_ext = collections.defaultdict(lambda: [0, 0])
    files = []
    for dirpath, _dirs, filenames in os.walk(args.directory):
        for name in filenames:
            full = os.path.join(dirpath, name)
            size = os.path.getsize(full)
            ext = os.path.splitext(name)[1].lower() or "(none)"
            by_ext[ext][0] += 1
            by_ext[ext][1] += size
            files.append((size, os.path.relpath(full, args.directory)))
    total = sum(v[1] for v in by_ext.values())
    print(f"Total: {len(files)} files, {total} bytes")
    for ext, (count, size) in sorted(by_ext.items(), key=lambda kv: -kv[1][1]):
        print(f"{ext:12s} {count:6d} files {size:12d} bytes")
    print("Largest files:")
    for size, rel in sorted(files, reverse=True)[: args.largest]:
        print(f"  {size:12d}  {rel}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
