#!/usr/bin/env python3
"""Pally reference helper: Compare an agent-arranged total with booking direct on identical terms; a positive difference means direct is cheaper.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Compare an agent-arranged total with booking direct on identical terms; a positive difference means direct is cheaper.")
    p.add_argument('--agent-total',type=float,required=True);p.add_argument('--direct-total',type=float,required=True)
    a = p.parse_args()
    d=a.agent_total-a.direct_total;pct=(d/a.direct_total*100) if a.direct_total else 0;print(f'difference={d:.2f} ({pct:.1f}% vs direct) cheaper={"direct" if d>0 else "agent" if d<0 else "equal"}')


if __name__ == "__main__":
    main()
