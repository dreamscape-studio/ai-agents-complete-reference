#!/usr/bin/env python3
"""Audit file permissions under a directory.

Flags world-writable files and world-readable files whose names look
sensitive. Reports paths and modes only; never reads file contents.
"""
import argparse, os, stat, sys

SENSITIVE = ("config", "credential", "secret", "token", "key", "auth", "session")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="directory to audit")
    args = ap.parse_args()
    problems = 0
    for dirpath, _dirs, filenames in os.walk(args.directory):
        for name in filenames:
            full = os.path.join(dirpath, name)
            mode = stat.S_IMODE(os.stat(full).st_mode)
            rel = os.path.relpath(full, args.directory)
            if mode & stat.S_IWOTH:
                print(f"{rel}: world-writable ({oct(mode)})"); problems += 1
            elif mode & stat.S_IROTH and any(word in name.lower() for word in SENSITIVE):
                print(f"{rel}: sensitive-looking name is world-readable ({oct(mode)})"); problems += 1
    print(f"{problems} permission problem(s).")
    return 0 if problems == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
