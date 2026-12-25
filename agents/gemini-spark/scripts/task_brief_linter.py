#!/usr/bin/env python3
"""Check a Task brief for outcome, sources, boundary, and deliverable keywords. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,sys
def main():
 p=argparse.ArgumentParser(description='Lint a Gemini Task brief');p.add_argument('file');a=p.parse_args()
 t=open(a.file).read().lower()
 checks={'outcome':['deliver','produce','create','summar'],'sources':['gmail','calendar','drive','docs','sheets','search','maps'],'boundary':['ask','approve','confirm','do not','never'],'deliverable':['doc','sheet','slides','pdf','list','table','draft']}
 for k,words in checks.items(): print(k,'OK' if any(w in t for w in words) else 'MISSING')
if __name__=='__main__': main()
