#!/usr/bin/env python3
# wav_waveform_peaks.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 wav_waveform_peaks.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Print per-bucket peak amplitudes of a WAV file as an ASCII waveform.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import struct, wave

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("input", help="WAV file to inspect")
    p.add_argument("--buckets", type=int, default=60, help="Number of buckets (default 60)")
def run(a):
    try:
        with wave.open(a.input, "rb") as w:
            channels, width, rate, frames = (w.getnchannels(), w.getsampwidth(),
                                             w.getframerate(), w.getnframes())
            raw = w.readframes(frames)
    except (wave.Error, EOFError) as e:
        raise SystemExit("error: cannot read WAV: %s" % e)
    if width != 2:
        raise SystemExit("error: only 16-bit WAV is supported by this script")
    samples = struct.unpack("<%dh" % (len(raw) // 2), raw)
    mono = samples[::channels] if channels > 1 else samples
    buckets = max(a.buckets, 1)
    lines = ["channels: %d  sample_rate: %d  frames: %d" % (channels, rate, frames)]
    for i in range(buckets):
        chunk = mono[i * len(mono) // buckets:(i + 1) * len(mono) // buckets]
        peak = max((abs(s) for s in chunk), default=0) / 32768
        lines.append("%3d |%s %.2f" % (i + 1, "#" * int(peak * 40), peak))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Print per-bucket peak amplitudes of a WAV file as an ASCII waveform.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
