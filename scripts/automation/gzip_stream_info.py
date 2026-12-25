#!/usr/bin/env python3
# gzip_stream_info.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gzip_stream_info.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report gzip header fields and decompressed size (streamed, writes nothing).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import gzip, struct
from datetime import datetime, timezone

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def transform(data, a):
    if not data.startswith(b"\x1f\x8b") or len(data) < 18:
        raise SystemExit("error: not gzip data")
    mtime = struct.unpack("<I", data[4:8])[0]
    when = (datetime.fromtimestamp(mtime, timezone.utc).isoformat() if mtime else "not stored")
    try:
        plain = gzip.decompress(data)
    except OSError as e:
        raise SystemExit("error: cannot decompress: %s" % e)
    return ("compressed_bytes: %d\ndecompressed_bytes: %d\nratio: %.2f\nstored_mtime_utc: %s"
            % (len(data), len(plain), len(plain) / len(data) if data else 0, when))

def main():
    p = argparse.ArgumentParser(description='Report gzip header fields and decompressed size (streamed, writes nothing).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
