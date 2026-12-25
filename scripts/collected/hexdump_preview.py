#!/usr/bin/env python3
# hexdump_preview.py
# Source: lucasayres/python-tools (tools/hexdump.py)
# Author: Lucas Ayres
# Licence: MIT
# Source URL: https://github.com/lucasayres/python-tools/blob/HEAD/tools/hexdump.py
# Usage: python3 hexdump_preview.py FILE [--limit BYTES]
# Adaptation: Bounded preview (default 512 bytes) of the source hexdump idea; read-only.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse
def main():
    p = argparse.ArgumentParser(description="Print a bounded hexdump preview of a local file.")
    p.add_argument("file"); p.add_argument("--limit", type=int, default=512)
    a = p.parse_args()
    with open(a.file, "rb") as f:
        data = f.read(max(0, a.limit))
    for off in range(0, len(data), 16):
        chunk = data[off:off+16]
        hexpart = " ".join("%02x" % b for b in chunk)
        text = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        print("%08x  %-47s  %s" % (off, hexpart, text))
if __name__ == "__main__":
    main()
