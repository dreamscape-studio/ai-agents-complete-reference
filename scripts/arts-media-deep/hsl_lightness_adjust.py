#!/usr/bin/env python3
# hsl_lightness_adjust.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hsl_lightness_adjust.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Adjust HSL lightness and report resulting RGB values.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    import colorsys
    h=(a.hue%360)/360; s=min(max(a.saturation,0),100)/100; l=min(max(a.lightness+a.delta,0),100)/100
    r,g,b=colorsys.hls_to_rgb(h,l,s)
    return f"adjusted HSL=({a.hue:g},{a.saturation:g}%,{l*100:.1f}%) -> RGB=({round(r*255)},{round(g*255)},{round(b*255)}) hex=#{round(r*255):02X}{round(g*255):02X}{round(b*255):02X}"

def main():
    p = argparse.ArgumentParser(description='Adjust HSL lightness and report resulting RGB values.')
    p.add_argument("--hue", type=float, default=210, help='Hue degrees 0-360')
    p.add_argument("--saturation", type=float, default=60, help='Saturation percent')
    p.add_argument("--lightness", type=float, default=50, help='Lightness percent')
    p.add_argument("--delta", type=float, default=10, help='Lightness change points')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
