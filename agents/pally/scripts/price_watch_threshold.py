#!/usr/bin/env python3
"""Pally reference helper: Whether a watched price has crossed your target, and by how much.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Whether a watched price has crossed your target, and by how much.")
    p.add_argument('--current',type=float,required=True);p.add_argument('--target',type=float,required=True)
    a = p.parse_args()
    print(f'{"alert: at or below target" if a.current<=a.target else "no alert"} difference={a.current-a.target:.2f}')


if __name__ == "__main__":
    main()
