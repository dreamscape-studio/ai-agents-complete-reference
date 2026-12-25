#!/usr/bin/env python3
"""Trim a digest text file to a word budget at sentence boundaries. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,re
def main():
 p=argparse.ArgumentParser(description='Trim digest to word budget at sentence boundaries');p.add_argument('file');p.add_argument('--words',type=int,default=150);a=p.parse_args()
 sents=re.split(r'(?<=[.!?]) ',open(a.file).read().strip());out=[];n=0
 for s in sents:
  if n+len(s.split())>a.words: break
  out.append(s);n+=len(s.split())
 print(' '.join(out))
if __name__=='__main__': main()
