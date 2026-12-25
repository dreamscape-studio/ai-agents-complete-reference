#!/usr/bin/env python3
"""List files under a folder with sizes, read-only. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,os
def main():
 p=argparse.ArgumentParser(description='Read-only file inventory');p.add_argument('folder');a=p.parse_args()
 for root,dirs,files in os.walk(a.folder):
  for f in sorted(files):
   path=os.path.join(root,f);print(os.path.getsize(path),path)
if __name__=='__main__': main()
