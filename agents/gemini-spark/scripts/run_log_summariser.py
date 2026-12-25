#!/usr/bin/env python3
"""Summarise a task run log counting OK, ASK, and FAIL lines. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,collections
def main():
 p=argparse.ArgumentParser(description='Summarise run log OK/ASK/FAIL lines');p.add_argument('file');a=p.parse_args()
 c=collections.Counter()
 for line in open(a.file):
  for k in ('OK','ASK','FAIL'):
   if line.startswith(k): c[k]+=1
 print(dict(c))
if __name__=='__main__': main()
