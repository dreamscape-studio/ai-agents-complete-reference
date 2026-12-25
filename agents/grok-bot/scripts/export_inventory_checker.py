"""Check that exported files listed in a text file (one path per line) exist and are non-empty."""
import argparse, os, sys
def main():
    p=argparse.ArgumentParser(description="Verify an export inventory list against the filesystem.")
    p.add_argument("list_file",help="text file, one path per line; # lines are comments")
    a=p.parse_args(); missing=0
    for line in open(a.list_file,encoding="utf-8"):
        path=line.strip()
        if not path or path.startswith("#"): continue
        path=os.path.expanduser(path)
        if not os.path.isfile(path): print(f"MISSING {path}"); missing+=1
        elif os.path.getsize(path)==0: print(f"EMPTY   {path}"); missing+=1
        else: print(f"OK      {path} ({os.path.getsize(path):,} bytes)")
    return 1 if missing else 0
if __name__=="__main__": sys.exit(main())
