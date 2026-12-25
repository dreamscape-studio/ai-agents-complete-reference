#!/usr/bin/env python3
"""Score a markdown checklist of - [x] and - [ ] items. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Score a markdown checklist');p.add_argument('file');a=p.parse_args()
 t=open(a.file).read();done=t.count('- [x]')+t.count('- [X]');open_=t.count('- [ ]')
 print(f'done={done} open={open_} percent={round(100*done/(done+open_),1) if done+open_ else 0}')
if __name__=='__main__': main()
