#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Compute grocery gaps: needed minus pantry stock."""
import argparse
def parse(s):
    d={}
    for part in s.split(","):
        k,v=part.split(":"); d[k.strip().lower()]=float(v)
    return d
def main():
    p=argparse.ArgumentParser(description="Grocery gaps from pantry stock")
    p.add_argument("--needed",default="milk:2,eggs:12,rice:1")
    p.add_argument("--pantry",default="milk:1,eggs:12")
    a=p.parse_args(); need=parse(a.needed); have=parse(a.pantry)
    for k in sorted(need):
        gap=need[k]-have.get(k,0)
        if gap>0: print(f"Buy {gap:g} x {k}")
if __name__=="__main__": main()
