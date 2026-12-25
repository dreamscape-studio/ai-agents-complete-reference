#!/usr/bin/env python3
"""Verify files against a manifest produced by backup_manifest.py.

Reports missing, changed and unexpected files. Read-only.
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
    ap.add_argument("manifest", help="manifest JSON file")
    ap.add_argument("--root", help="directory to verify (default: root stored in manifest)")
    args = ap.parse_args()
    with open(args.manifest, encoding="utf-8") as f:
        data = json.load(f)
    root = args.root or data["root"]
    problems = 0
    seen = set()
    for entry in data["files"]:
        seen.add(entry["path"])
        full = os.path.join(root, entry["path"])
        if not os.path.isfile(full):
            print(f"MISSING {entry['path']}"); problems += 1
        elif digest(full) != entry["sha256"]:
            print(f"CHANGED {entry['path']}"); problems += 1
    for dirpath, _dirs, filenames in os.walk(root):
        for name in filenames:
            rel = os.path.relpath(os.path.join(dirpath, name), root)
            if rel not in seen:
                print(f"UNEXPECTED {rel}"); problems += 1
    print("Manifest verified clean." if problems == 0 else f"{problems} problem(s) found.")
    return 0 if problems == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
