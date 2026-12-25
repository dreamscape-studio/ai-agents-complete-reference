#!/usr/bin/env python3
"""Rank asks by urgency and value scores from name:urgency:value items.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Rank asks by urgency and value scores from name:urgency:value items.")
    p.add_argument("--asks",required=True);a=p.parse_args();items=[]
    for part in a.asks.split(","):
        name,u,v=part.rsplit(":",2);items.append((float(u)*float(v),name.strip()))
    for score,name in sorted(items,reverse=True): print(f"{name} score={score:.1f}")

if __name__=="__main__":
    main()
