#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Track gift budget spent versus planned per person."""
import argparse
def main():
    p=argparse.ArgumentParser(description="Gift budget tracker")
    p.add_argument("gifts",nargs="*",default=["Mum:50:42","Dad:40:40","Sam:30:0"],help="name:budget:spent")
    a=p.parse_args(); tb=ts=0
    for g in a.gifts:
        n,b,s=g.split(":"); b=float(b); s=float(s); tb+=b; ts+=s; print(f"{n}: spent {s:.2f} of {b:.2f}, left {b-s:.2f}")
    print(f"Total: spent {ts:.2f} of {tb:.2f}")
if __name__=="__main__": main()
