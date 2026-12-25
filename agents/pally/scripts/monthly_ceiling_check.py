#!/usr/bin/env python3
"""Pally reference helper: Check plan, Cloud Mac and purchases against one monthly ceiling.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Check plan, Cloud Mac and purchases against one monthly ceiling.")
    p.add_argument('--ceiling',type=float,required=True);p.add_argument('--plan',type=float,default=0);p.add_argument('--cloud-mac',type=float,default=0);p.add_argument('--purchases',type=float,default=0)
    a = p.parse_args()
    total=a.plan+a.cloud_mac+a.purchases;print(f'total={total:.2f} ceiling={a.ceiling:.2f} {"within" if total<=a.ceiling else "OVER"} by {abs(a.ceiling-total):.2f}')


if __name__ == "__main__":
    main()
