#!/usr/bin/env python3
"""Generate a backup manifest: relative path, size and SHA-256 per file.

Walks a directory read-only and prints JSON to stdout, or writes it with
--output. Store the manifest separately from the backup it describes.
"""
import argparse, hashlib, json, os, sys

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="directory to inventory")
    ap.add_argument("--output", help="write manifest JSON here instead of stdout")
    args = ap.parse_args()
    entries = []
    for dirpath, dirnames, filenames in os.walk(args.directory):
        dirnames.sort()
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            entries.append({
                "path": os.path.relpath(full, args.directory),
                "size": os.path.getsize(full),
                "sha256": digest(full),
            })
    text = json.dumps({"root": os.path.abspath(args.directory), "files": entries}, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Wrote {len(entries)} entries to {args.output}")
    else:
        print(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
