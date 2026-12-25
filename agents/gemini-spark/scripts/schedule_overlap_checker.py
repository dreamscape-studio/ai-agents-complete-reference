#!/usr/bin/env python3
"""Report overlaps between simple HH:MM-HH:MM schedule windows. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def mins(s):
 h,m=map(int,s.split(':'));return h*60+m
def main():
 p=argparse.ArgumentParser(description='Check schedule window overlaps');p.add_argument('windows',nargs='+',help='HH:MM-HH:MM');a=p.parse_args()
 w=sorted((mins(x.split('-')[0]),mins(x.split('-')[1]),x) for x in a.windows)
 for i in range(len(w)-1):
  if w[i][1]>w[i+1][0]: print('OVERLAP',w[i][2],w[i+1][2])
 print('checked',len(w))
if __name__=='__main__': main()
