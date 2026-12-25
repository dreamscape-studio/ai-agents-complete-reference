#!/usr/bin/env python3
"""Deduplicate a list of source URLs while keeping order. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Deduplicate source URLs keeping order');p.add_argument('file');a=p.parse_args()
 seen=set()
 for line in open(a.file):
  u=line.strip()
  if u and u not in seen: seen.add(u);print(u)
if __name__=='__main__': main()
