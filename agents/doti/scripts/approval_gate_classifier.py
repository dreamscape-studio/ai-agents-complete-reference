#!/usr/bin/env python3
"""Classify a proposed Doti action into free, gated, or never bands by keywords."""
import argparse
GATED = ["send","invite","book","buy","purchase","pay","submit","share","delete","cancel","post"]
FREE = ["research","summarize","draft","compare","find","check","prepare","list"]
def classify(action):
    low = action.lower()
    if any(k in low for k in GATED): return "GATED - approve exact recipient, amount, wording first"
    if any(k in low for k in FREE): return "FREE - research/draft band"
    return "UNCLEAR - treat as gated until you classify it"
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", help="e.g. 'book the flight' or 'compare vacuums'")
    a = p.parse_args()
    print(classify(a.action))
if __name__ == "__main__":
    main()
