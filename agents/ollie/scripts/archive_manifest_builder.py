#!/usr/bin/env python3
"""Build a SHA-256 manifest of a migration archive folder.

Lists each file with size and hash so later readers can verify the
archive was not altered, and spot what is missing. Read-only: this
script never modifies the folder. For records kept after Ollie's
2026-11-06 shutdown. Stdlib only; no network.
"""
import argparse, hashlib, os

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", nargs="?", default=".", help="archive folder (default: current directory)")
    p.add_argument("--max-files", type=int, default=500, help="safety cap on files listed")
    a = p.parse_args(argv)
    entries = []
    for base, dirs, files in os.walk(a.folder):
        dirs.sort()
        for name in sorted(files):
            path = os.path.join(base, name)
            entries.append((os.path.relpath(path, a.folder), os.path.getsize(path), digest(path)))
            if len(entries) >= a.max_files:
                break
    for rel, size, sha in entries:
        print(f"{sha}  {size:>10}  {rel}")
    print(f"\n{len(entries)} file(s). Add a human manifest note: what is here, what is missing, what is NOT VERIFIED.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
