#!/usr/bin/env python3
# m3u_playlist_preview.py
# Source: ramonvanraaij/Scripts (linux/batocera/create_m3u.py)
# Author: Ramon van Raaij
# Copyright (c) Ramon van Raaij. BSD-3-Clause conditions in NOTICE.
# Licence: BSD-3-Clause
# Source URL: https://github.com/ramonvanraaij/Scripts/blob/HEAD/linux/batocera/create_m3u.py
# Usage: python3 m3u_playlist_preview.py DIRECTORY
# Adaptation: Preview-only adaptation: groups multi-disc files and prints the .m3u contents that would be created; writes nothing.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, os, re
from collections import defaultdict
DISC = re.compile(r"\s*[\(\[]\s*(?:disc|disk|cd)\s*\d+\s*[\)\]]", re.IGNORECASE)
def main():
    p = argparse.ArgumentParser(description="Preview .m3u playlists for multi-disc files in a directory (writes nothing).")
    p.add_argument("directory"); a = p.parse_args()
    groups = defaultdict(list)
    for name in sorted(os.listdir(a.directory)):
        if DISC.search(name):
            groups[DISC.sub("", os.path.splitext(name)[0]).strip()].append(name)
    if not groups:
        print("no multi-disc files found")
    for title in sorted(groups):
        print("# would create: %s.m3u" % title)
        for name in sorted(groups[title]):
            print(name)
if __name__ == "__main__":
    main()
