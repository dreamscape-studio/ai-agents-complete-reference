#!/usr/bin/env python3
"""Pally reference helper: Print a fallback order for channels, putting your tested channels first.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Print a fallback order for channels, putting your tested channels first.")
    p.add_argument('--tested',nargs='+',required=True,help='channels you have tested, best first')
    a = p.parse_args()
    known=['imessage','whatsapp','telegram','rcs','email','call'];order=a.tested+[c for c in known if c not in a.tested];print(' -> '.join(order))


if __name__ == "__main__":
    main()
